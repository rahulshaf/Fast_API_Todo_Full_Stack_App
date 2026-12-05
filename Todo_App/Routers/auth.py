from fastapi import APIRouter,Depends,status,HTTPException,Request
from typing import Annotated
from pydantic import BaseModel,Field
from ..model import Users
from passlib.context import CryptContext
from ..database import SessionLocal
from sqlalchemy.orm import session
from sqlalchemy.exc import IntegrityError
from fastapi.security import OAuth2PasswordRequestForm,OAuth2PasswordBearer
from jose import jwt,JWTError
from datetime import timedelta,timezone,datetime
from fastapi.templating import Jinja2Templates
router=APIRouter(
    prefix="/auth",
    tags=['auth']
)

from ..config import SECRETE_KEY,ALGORITHM,ACCESS_TOKEN_EXPIRES_MINUTE

bcrypt_context=CryptContext(schemes=['bcrypt'],deprecated='auto')
Oauth2_Schema = OAuth2PasswordBearer(tokenUrl='/auth/token')




class Create_User_Request(BaseModel):
    email:str
    username:str
    first_name:str
    last_name:str
    password: str
    role: str
    phone_number:str=Field(min_length=10)
class Token(BaseModel):
    access_token:str
    token_type:str
# create database connection


def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
db_dependency=Annotated[session,Depends(get_db)]



############### Front End HTML Pages Render############

templates= Jinja2Templates(directory="Todo_App/Templates") #fronend

@router.get("/login-page")
async def render_login_page(request:Request):
    return templates.TemplateResponse(request=request,name='login.html')

@router.get("/register-page")
async def render_login_page(request:Request):
    return templates.TemplateResponse(request=request,name='register.html')
    
    
####################### End Front End ############
    






############# Back End API Code ###########3

def validate_credentials(username:str,password:str,db):
    user_model=db.query(Users).filter(Users.username==username).first()
    if user_model is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="User not found")
    if bcrypt_context.verify(password,user_model.hashed_password):
        return user_model
    raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="User Credential incorrect")

def create_access_token(username:str,user_id:int,user_role:str,expire_delta:timedelta):
    encode={'sub':username,'id':user_id,'role':user_role}
    expires=datetime.now(timezone.utc)+expire_delta
    encode.update({'exp':expires})
    return jwt.encode(encode,SECRETE_KEY,algorithm=ALGORITHM)

def get_current_user(token: Annotated[str,Depends(Oauth2_Schema)]):
    try:
        payload=jwt.decode(token,SECRETE_KEY,algorithms=ALGORITHM)
        username=payload.get("sub")
        id=payload.get("id")
        role =payload.get("role")
        if username is None or id is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid token")
        return {
            'username':username,
            'id':id,
            'role':role
        }
    except JWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid or expired token")

user_dependency=Annotated[dict,Depends(get_current_user)]

@router.post("/",status_code=status.HTTP_201_CREATED)
async def create_new_user(db:db_dependency,create_user: Create_User_Request):
    user_model = Users(
        email=create_user.email,
        username=create_user.username,
        first_name=create_user.first_name,
        last_name=create_user.last_name,
        hashed_password=bcrypt_context.hash(create_user.password),
        role="Todo User",
        is_active= True,
        phone_number=create_user.phone_number
        
    )
    
    try:
         db.add(user_model)
         db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail="Username or email already exist")
        
   


@router.post("/token",response_model=Token,status_code=status.HTTP_201_CREATED)
async def login_for_access_token(formdata: Annotated[OAuth2PasswordRequestForm,Depends()],db:db_dependency):
    username=formdata.username
    password=formdata.password
    user= validate_credentials(username,password,db)
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not authenticated")
    if not user.is_active:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="Inactive user")
    token=create_access_token(user.username,user.id,user.role,timedelta(minutes=ACCESS_TOKEN_EXPIRES_MINUTE))
    return Token(access_token=token,token_type="bearer")
    
