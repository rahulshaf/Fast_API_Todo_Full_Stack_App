from fastapi import FastAPI,Request,status
from .model import Base
from .database import engine
from .Routers import auth,todo,admin,user
from fastapi.staticfiles import StaticFiles #frontend
from fastapi.responses import RedirectResponse

app=FastAPI() 

Base.metadata.create_all(bind=engine) # create the table in dataBase bind to it and table link to Base
app.mount("/static",StaticFiles(directory="Todo_App/static"),name="static")#frontend

@app.get("/")
def home(request:Request):
    return RedirectResponse("/todos/todo-page",status_code=status.HTTP_303_SEE_OTHER)

@app.get("/healthy")
async def health_check():
    return {'status':'healthy'}

app.include_router(auth.router)
app.include_router(todo.router)
app.include_router(admin.router)
app.include_router(user.router)


        


