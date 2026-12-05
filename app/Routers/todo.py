from fastapi import Depends,Path,status,HTTPException,APIRouter,Request
from ..database import SessionLocal
from sqlalchemy.orm import session
from ..model import Todo
from typing import Annotated
from pydantic import BaseModel,Field
from .auth import get_current_user
from fastapi.templating import Jinja2Templates
from fastapi.responses import RedirectResponse

router=APIRouter(
    prefix="/todos",
    tags=['todo']
)

current_user_dependency = Annotated[dict,Depends(get_current_user)]


# create database connection
def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()
db_dependency=Annotated[session,Depends(get_db)]
        


# create Pydantic todo Request
class Todo_Request(BaseModel):
    title: str = Field(min_length=3)
    description: str =Field(min_length=3)
    priority: int = Field(gt=0,lt=6)
    complete: bool
    
################# Front End ###############

templates= Jinja2Templates(directory="Todo_App/Templates") #fronend
def redirect_to_login():
    redirect_response=RedirectResponse("/auth/login-page",status_code=status.HTTP_303_SEE_OTHER)
    redirect_response.delete_cookie(key='access_token')
    return redirect_response

@router.get("/todo-page")
async def render_todo_page(request:Request,db:db_dependency):
    try:
        user= get_current_user(request.cookies.get('access_token'))

        if user is None:
            return redirect_to_login()
        todo=db.query(Todo).filter(Todo.owner_id==user.get('id')).all()
        
        return templates.TemplateResponse(request,"todo.html",{"todos":todo,"user":user})
        
    
    except:
       return redirect_to_login()
    
@router.get("/add-todo-page")
def render_add_todo_page(request:Request):
    try:
        
        user= get_current_user(request.cookies.get('access_token'))
    
        if user is None:
            return redirect_to_login()
            
        return templates.TemplateResponse(request,"add-todo.html",{"user":user})
            
        
    except:
        return redirect_to_login()
    
    
@router.get("/edit-todo-page/{todo_id}")
async def render_edit_todo_page(todo_id:int,db:db_dependency,request:Request):
    try:
        user=get_current_user(request.cookies.get('access_token'))
        if user is None:
            redirect_to_login()
        todo=db.query(Todo).filter(Todo.id==todo_id).first()
        return templates.TemplateResponse(request,"edit-todo.html",{"user":user,"todo":todo})
    
        
    except :
        
        return redirect_to_login()
    
################ End Point ##############
@router.get("/",status_code=status.HTTP_200_OK)
async def read_all(user:current_user_dependency,db: db_dependency ):
    if user is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="User could not Autheticated")
    return  db.query(Todo).filter(Todo.owner_id==user.get('id')).all()
   

@router.get("/{todo_id}",status_code=status.HTTP_200_OK)
async def read_todo_by_id(user:current_user_dependency,db:db_dependency,todo_id:int =Path(gt=0)):
    if user is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="User could not Autheticated")
    todo_model =db.query(Todo).filter(Todo.id==todo_id).filter(Todo.owner_id==user.get('id')).first()
    if todo_model is not None:
        return todo_model
    raise HTTPException(status_code=404,detail="Todo not found")

# Create new Todo
@router.post("/",status_code=status.HTTP_201_CREATED)
async def create_Todo(user:current_user_dependency,db:db_dependency,todo_request:Todo_Request):
    print(user)
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="User could not Autheticated")
    todo_model= Todo(**todo_request.model_dump(),owner_id=user['id'])
    db.add(todo_model)
    db.commit()

#update todo
@router.put("/{todo_id}",status_code=status.HTTP_204_NO_CONTENT)
async def update_todo(user:current_user_dependency,db:db_dependency,todo_request:Todo_Request,todo_id:int =Path(gt=0)):
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="User could not Autheticated")
    todo_model=db.query(Todo).filter(todo_id==Todo.id).filter(Todo.owner_id==user.get('id')).first()
    if todo_model is None:
        raise HTTPException(status_code=404,detail="Todo not found")
    todo_model.title=todo_request.title
    todo_model.description=todo_request.description
    todo_model.priority=todo_request.priority
    todo_model.complete=todo_request.complete
    db.add(todo_model)
    db.commit()
    
#delete todo
@router.delete("/{todo_id}",status_code=status.HTTP_204_NO_CONTENT)
async def delete_todo(user:current_user_dependency,db:db_dependency,todo_id: int = Path(gt=0)):
    if user is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="User could not Autheticated")
    todo_model=db.query(Todo).filter(Todo.id==todo_id).filter(Todo.owner_id==user.get('id')).first()
    if todo_model is None:
        raise HTTPException(status_code=404,detail="Todo not found")
    db.delete(todo_model)
    db.commit()