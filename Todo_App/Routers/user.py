from fastapi import APIRouter,Depends,status,HTTPException,Request
from typing import Annotated
from pydantic import BaseModel,Field
from ..model import Users
from passlib.context import CryptContext
from ..database import SessionLocal
from sqlalchemy.orm import session
from .auth import get_current_user
from fastapi.templating import Jinja2Templates
from fastapi.responses import RedirectResponse

bcrypt_context=CryptContext(schemes=['bcrypt'],deprecated='auto')

user_dependency = Annotated[dict,Depends(get_current_user)]
router=APIRouter(
    prefix="/user",
    tags=['user']
)

class Change_Password_Request(BaseModel):
    current_password:str
    new_password:str = Field(min_length=6)
    
class Update_User_Profile(BaseModel):
    first_name:str=Field(min_length=1)
    last_name:str
    phone_number:str = Field(min_length=10)


def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
db_dependency=Annotated[session,Depends(get_db)]

#######################Front End#####################
templates= Jinja2Templates(directory="Todo_App/Templates") #fronend
def redirect_to_login():
    redirect_response=RedirectResponse("/auth/login-page",status_code=status.HTTP_303_SEE_OTHER)
    redirect_response.delete_cookie(key='access_token')
    return redirect_response

@router.get("/user-profile-page")
async def render_profile_Page(db:db_dependency,request:Request):
    try:
        user= get_current_user(request.cookies.get('access_token'))
    

        if user is None:
            return redirect_to_login()
        user_model=db.query(Users).filter(Users.id==user.get('id')).first()
        return templates.TemplateResponse(request,"user-profile.html",{"user":user_model})
    except Exception as e:
        return redirect_to_login()

@router.get("/edit-user-profile-page")
async def render_edit_profile_Page(db:db_dependency,request:Request):
    try:
        user= get_current_user(request.cookies.get('access_token'))
    

        if user is None:
            return redirect_to_login()
        user_model=db.query(Users).filter(Users.id==user.get('id')).first()
        return templates.TemplateResponse(request,"edit_profile.html",{"user":user_model})
    except Exception as e:
        print(e)
        return redirect_to_login()
    

@router.get("/edit-change-password-page")
async def render_change_password_Page(db:db_dependency,request:Request):
    try:
        user= get_current_user(request.cookies.get('access_token'))
    

        if user is None:
            return redirect_to_login()
        user_model=db.query(Users).filter(Users.id==user.get('id')).first()
        return templates.TemplateResponse(request,"change-password.html",{"user":user_model})
    except Exception as e:
        print(e)
        return redirect_to_login()    
###########Back END############
    

@router.get("/",status_code=status.HTTP_200_OK)
async def current_user(user:user_dependency,db:db_dependency):
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="User not authenticated")
    user_model= db.query(Users).filter(Users.id==user.get('id')).first()
    if user_model is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User is not found")
    user_data=user_model.__dict__.copy()
    user_data.pop('hashed_password')
    return user_data

@router.put("/change_password",status_code=status.HTTP_204_NO_CONTENT)
async def change_password(user:user_dependency,db:db_dependency,password_request:Change_Password_Request):
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="User not authenticated")
    userid=user.get('id')
    current_password=password_request.current_password
    new_password=password_request.new_password
    user_model = db.query(Users).filter(Users.id==userid).first()
    if not bcrypt_context.verify(current_password,user_model.hashed_password):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="Incorrect current password")
    user_model.hashed_password=bcrypt_context.hash(new_password)
    db.add(user_model)
    db.commit()
    
@router.put("/update_user_profile",status_code=status.HTTP_204_NO_CONTENT)
async def update_user_profile(user:user_dependency,db:db_dependency,user_profile:Update_User_Profile):
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="User not authenticated")
    user_model=db.query(Users).filter(Users.id==user.get('id')).first()
    if user_model is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="User not found")
    user_model.phone_number=user_profile.phone_number
    user_model.first_name=user_profile.first_name
    user_model.last_name=user_profile.last_name
    db.add(user_model)
    db.commit()
    

        
    