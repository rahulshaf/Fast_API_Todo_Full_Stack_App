from .utils import *
from ..Routers.user import get_db,get_current_user
from fastapi import status

app.dependency_overrides[get_db]=overide_get_db
app.dependency_overrides[get_current_user]=overide_current_user

def test_get_current_user(test_user):
    response= client.get("/user")
    assert response.status_code==status.HTTP_200_OK
    assert response.json()["email"]=="test@12345"
    assert response.json()["username"]=="testuser"
    assert response.json()["first_name"]=="test"
    assert response.json()["last_name"]=="user"
    assert response.json()["role"]=="admin"
    assert response.json()["is_active"]==True
    assert response.json()["phone_number"]=="(91+)-1234567892"
    
def test_change_user_password(test_user):
    response=client.put("/user/change_password",json={'current_password':"test123456",'new_password':"newpassword12345"})
    assert response.status_code==status.HTTP_204_NO_CONTENT
    
def test_change_user_password_invalid_current_password(test_user):
    response=client.put("/user/change_password",json={'current_password':"test123",'new_password':"newpassword12345"})
    assert response.status_code==status.HTTP_400_BAD_REQUEST
    assert response.json()=={'detail':"Incorrect current password"}
    
def test_update_phone_number(test_user):
    response=client.put("/user/update_phone_number",json={'phone_number':'(91+): 7877566677'})
    assert response.status_code==status.HTTP_204_NO_CONTENT