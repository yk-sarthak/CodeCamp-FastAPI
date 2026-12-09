import jwt
from app import schemas
from app.config import settings
from tests.database import client,session
import pytest



# def test_root(client):
#     response = client.get("/")
#     assert response.status_code == 200
#     assert response.json() == {"message": "Welcome to my api"}

def test_create_user(client):
    response = client.post(
        "/users/",
        json={"email": "test@example.com","password": "testpassword"}
    )
    new_user = schemas.UserOut(**response.json())
    assert response.status_code == 201
    assert new_user.email == "test@example.com"


def test_login_user(test_user,client):
    response = client.post(
        "/login",
        data={"username": test_user['email'], "password": test_user['password']}
    )
    login_res=schemas.Token(**response.json())
    payload=jwt.decode(login_res.access_token, settings.secret_key,algorithms=[settings.algorithm])
    id=payload.get("user_id")
    assert id == test_user['id']
    assert login_res.token_type == "bearer"
    assert response.status_code == 200