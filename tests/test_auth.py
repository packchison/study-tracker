import jwt
from datetime import datetime,timedelta,timezone
from app.core.security import SECRET_KEY
def test_login_success(client):
    client.post("/api/v1/users/", json={"username": "rayo", "email": "rayo@example.com", "password": "password123"})
    response=client.post("/api/v1/auth/login", data={"username": "rayo@example.com", "password": "password123"})
    assert response.status_code==200
    body=response.json()
    assert body["token_type"]=="bearer"
    assert body["access_token"]

def test_login_wrong_password(client):
    client.post("/api/v1/users/", json={"username": "rayo", "email": "rayo@example.com", "password": "password123"})
    response=client.post("/api/v1/auth/login", data={"username": "rayo@example.com", "password": "wrong"})
    assert response.status_code==401

def test_login_unknown_email(client):
    response=client.post("/api/v1/auth/login", data={"username": "nobody@example.com", "password": "password123"})
    assert response.status_code==401
    assert response.json()["detail"]=="Incorrect email or password"

def test_me_with_token(client,auth_headers):
    response=client.get("/api/v1/users/me",headers=auth_headers)
    assert response.status_code==200
    assert response.json()["email"]=="rayo@example.com"

def test_me_without_token(client):
    response=client.get("/api/v1/users/me")
    assert response.status_code==401

def test_me_with_invalid_token(client):
    response=client.get("/api/v1/users/me",headers={"Authorization": "Bearer invalid.token.here"})
    assert response.status_code==401

def test_me_with_expired_token(client,auth_headers):
    expired_token=jwt.encode(
        {
            "sub":"1",
            "exp":datetime.now(timezone.utc) - timedelta(minutes=1)
            },
            SECRET_KEY,
            algorithm="HS256",
    )
    response=client.get("/api/v1/users/me",headers={"Authorization": f"Bearer {expired_token}"})
    assert response.status_code==401