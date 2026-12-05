from app.models.user import User
from app.core.security import verify_password
def test_register_user(client,db_session):
    response=client.post("/api/v1/users/", json={"username": "rayo", "email": "rayo@example.com", "password": "password123"})
    assert response.status_code==201
    body=response.json()
    assert body["username"]== "rayo"
    assert "password" not in body
    assert "hashed_password" not in body
    saved = db_session.get(User, body["id"])
    assert saved.hashed_password != "password123"                          # 平文のままではない
    assert verify_password("password123", saved.hashed_password)          # ハッシュとして正しく照合できる

def test_register_duplicate_email(client):
    response1=client.post("/api/v1/users/", json={"username": "rayo", "email": "rayo@example.com", "password": "password123"})
    assert response1.status_code==201
    response2=client.post("/api/v1/users/", json={"username": "rayo", "email": "rayo@example.com", "password": "password123"})
    assert response2.status_code==409