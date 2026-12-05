from ..database import Base
from fastapi.testclient import TestClient
from ..main import app
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from ..model import Todo,Users
from passlib.context import CryptContext

SQLALCHEMY_DATABASE_URL='sqlite:///./test_todosApp.db'
engine= create_engine(SQLALCHEMY_DATABASE_URL,connect_args={"check_same_thread":False},poolclass=StaticPool)

TestingSessionLocal=sessionmaker(autocommit=False,autoflush=False,bind=engine)
Base.metadata.create_all(bind=engine)

client = TestClient(app)

bcrypt_context=CryptContext(schemes=['bcrypt'],deprecated='auto')

def overide_get_db():
    db=TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        
def overide_current_user():
    return {
            'username':"test@gmail.com",
            'id':1,
            'role':'admin'
        }

@pytest.fixture
def test_todo():
    db=TestingSessionLocal()
    new_todo= Todo (
         title= "DSA",
            description= "Binary Search",
            priority = 1,
            complete =False,
            owner_id=1)
    db.add(new_todo)
    
    db.commit()
    db.refresh(new_todo)
    yield new_todo
    db.query(Todo).filter(Todo.id==new_todo.id).delete()
    db.commit()
    db.close()
    
@pytest.fixture
def db():
    db=TestingSessionLocal()
    yield db
    db.query(Todo).delete()
    db.query(Users).delete()
    db.commit()
    db.close()
    
@pytest.fixture
def test_user():
    db=TestingSessionLocal()
    user=Users(email="test@12345",
            username="testuser",
            first_name="test",
            last_name="user",
            hashed_password=bcrypt_context.hash("test123456"),
            role="admin",
            is_active= True,
            phone_number="(91+)-1234567892"
               )
    db.add(user)
    db.commit()
    db.refresh(user)
    yield user
    db.query(Users).filter(user.id==Users.id).delete()
    db.commit()
    db.close()
    
    
    