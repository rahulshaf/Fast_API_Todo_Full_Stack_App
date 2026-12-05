from .utils import *
from fastapi import status
from ..Routers.todo import get_current_user,get_db

app.dependency_overrides[get_db]=overide_get_db
app.dependency_overrides[get_current_user]=overide_current_user

def test_read_all_authenticated(test_todo):
    response=client.get("/todos")
    assert response.status_code== status.HTTP_200_OK
    assert len(response.json())>0
    assert response.json()[0]=={ 'title': "DSA",
                'description': "Binary Search",
                'priority': 1,
                'complete':False,
                'owner_id':1,
                'id':test_todo.id}
def test_read_one_authenticated(test_todo):
    response=client.get(f"/todos/{test_todo.id}")
    assert response.status_code== status.HTTP_200_OK
    assert len(response.json())>0
    assert response.json()=={ 'title': "DSA",
                'description': "Binary Search",
                'priority': 1,
                'complete':False,
                'owner_id':1,
                'id':test_todo.id}
def test_read_one_authenticated_not_found():
    response=client.get("/todos/88")
    assert response.status_code==status.HTTP_404_NOT_FOUND
    assert response.json()=={'detail':"Todo not found"}
    
def test_create_Todo(db):
    todo_req_json={
                'title': "DSA",
                'description': "Binary Search",
                'priority': 1,
                'complete':False
    }
    response = client.post("/todos",json=todo_req_json)
    todo=db.query(Todo).filter(Todo.title=="DSA").first()
    
    assert response.status_code==status.HTTP_201_CREATED
    assert todo is not None
    assert todo.title=="DSA"
    assert todo.description=="Binary Search"
    assert todo.priority==1
    assert todo.complete==False
    
def test_update_todo(test_todo,db):
    todo_req_json={
                    'title': "FastAPI",
                    'description': "LearnPytest",
                    'priority': 2,
                    'complete':True
            }
    response= client.put(f"/todos/{test_todo.id}",json=todo_req_json)
    assert response.status_code==status.HTTP_204_NO_CONTENT
    todo= db.query(Todo).filter(test_todo.id==Todo.id).first()
    assert todo is not None
    assert todo.title==todo_req_json['title']
    assert todo.description== todo_req_json["description"]
    assert todo.priority==todo_req_json["priority"]
    assert todo.complete==todo_req_json["complete"]
    
def test_update_todo_not_found():
    todo_req_json={
                        'title': "FastAPI",
                        'description': "LearnPytest",
                        'priority': 2,
                        'complete':True
                }
    response= client.put(f"/todos/{88}",json=todo_req_json)
    assert response.status_code==status.HTTP_404_NOT_FOUND
    assert response.json()=={"detail":"Todo not found"}
    
    
def test_delete_todo(test_todo,db):
    response= client.delete(f"/todos/{test_todo.id}")
    assert response.status_code==status.HTTP_204_NO_CONTENT
    todo= db.query(Todo).filter(test_todo.id==Todo.id).first()
    assert todo is None
   
    
def test_delete_todo_not_found():
    response= client.delete(f"/todos/{88}")
    assert response.status_code==status.HTTP_404_NOT_FOUND
    assert response.json()=={"detail":"Todo not found"}
    
    
    