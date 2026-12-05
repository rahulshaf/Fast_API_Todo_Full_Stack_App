from .utils import *
from ..Routers.auth import validate_credentials,create_access_token,get_current_user,get_db
import pytest
from fastapi import HTTPException
from datetime import timedelta,datetime,timezone
from jose import jwt

SECRETE_KEY="BrL7lYSO0sLStcH5QqOEKkViS2STClTMip9LMbaM7ZE="
ALGORITHM='HS256'

app.dependency_overrides[get_db]=overide_get_db

def test_validate_credentials(test_user):
    db=TestingSessionLocal()
    user_model =validate_credentials(username="testuser",password="test123456",db=db)
    assert user_model.username=="testuser"

def test_Invalid_Credential(test_user):
    db=TestingSessionLocal()
    with pytest.raises(HTTPException) as exc:
        validate_credentials(username="testuser",password="test1234",db=db)
    assert exc.value.status_code==401
    assert exc.value.detail=="User Credential incorrect"

def test_Invalid_Username(test_user):
    db=TestingSessionLocal()
    with pytest.raises(HTTPException) as exc:
        validate_credentials(username="testus",password="test1234",db=db)
    assert exc.value.status_code==401
    assert exc.value.detail=="User not found"
    
def test_Create_AccessToken():
   token =create_access_token("test123",1,'admin',timedelta(minutes=10))
   payload=jwt.decode(token,SECRETE_KEY,algorithms=ALGORITHM)
   assert payload.get('sub')=="test123"
   assert payload.get('id')==1
   assert payload.get('role')=='admin'
   
def test_get_current_user():
    token =create_access_token("test123",1,'admin',timedelta(minutes=10))
    current_user=get_current_user(token)
    assert current_user.get('username')=="test123"
    assert current_user.get('id')==1
    assert current_user.get('role')=='admin'
    
def test_expired_Token():
    encode={'sub':"test",'id':1,'role':'admin','exp':datetime.now(timezone.utc)-timedelta(minutes=5)}
    token=jwt.encode(encode,SECRETE_KEY,ALGORITHM)
    with pytest.raises(HTTPException) as exc:
        get_current_user(token=token)
    assert exc.value.status_code==401
    assert exc.value.detail=="Invalid or expired token"

def test_create_new_user(db):
    user_request={
         'email':'test1234@gmail.com',
        'username':"test",
            'first_name':'test',
            'last_name':'user',
            'password': 'test1234',
            'role': 'admin',
            'phone_number' :'(91+)- 1234567890',
    }
    response=client.post("/auth/",json=user_request)
    assert response.status_code==201
    user_model= db.query(Users).filter(Users.username=="test").first()
    assert user_model is not None
    assert user_model.username==user_request['username']
    
def test_get_Access_token(test_user):
    response= client.post("/auth/token",data={'username':'testuser','password':"test123456"})
    assert response.status_code==201
    assert 'access_token' in response.json()
    assert response.json()["token_type"]=='bearer'