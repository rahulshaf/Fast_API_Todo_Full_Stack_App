from fastapi import Depends,Path,status,HTTPException,APIRouter
from ..database import SessionLocal
from sqlalchemy.orm import session
from ..model import Todo
from typing import Annotated
from .auth import get_current_user

router=APIRouter(
      prefix="/admin",
      tags=['admin']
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

@router.get("/todo",status_code=status.HTTP_200_OK)
async def get_all_Todo(user:current_user_dependency,db:db_dependency):
    if user is None or user.get('role')!='admin':
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="User could not authenticated")
    return db.query(Todo).all()

@router.delete("/todo/{todo_id}",status_code=status.HTTP_204_NO_CONTENT)
async def delete_todo(user:current_user_dependency,db:db_dependency,todo_id:int=Path(gt=0)):
    if user is None or user.get('role')!='admin':
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="User could not authenticated")
    todo_model=db.query(Todo).filter(Todo.id==todo_id).first()
    if todo_model is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Todo not found")
    db.delete(todo_model)
    db.commit()
    
