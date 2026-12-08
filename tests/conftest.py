import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.database import Base
from app.api.deps import get_db
from app.models.user import User
from app.models.question import Question
from app.models.learning_record import LearningRecord
from app.database import engine
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

url=engine.url.set(database="study_tracker_test")
assert url.database.endswith("_test")

test_engine=create_engine(url)

TestSessionLocal=sessionmaker(
    bind=test_engine,
    autoflush=True,
    autocommit=False
)

def override_get_db():
    test_session=TestSessionLocal()
    try:
        yield test_session
    finally:
        test_session.close()

@pytest.fixture
def client():
    Base.metadata.create_all(bind=test_engine)
    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)
    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=test_engine)

@pytest.fixture
def db_session(client):
    session = TestSessionLocal()
    yield session
    session.close()

@pytest.fixture
def user(db_session):
    user=User(username="test",email="test@example.com",hashed_password="dummy")
    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)
    return user

@pytest.fixture
def other_user(db_session):
    other=User(username="other",email="other@example.com",hashed_password="dummy")
    db_session.add(other)
    db_session.commit()
    db_session.refresh(other)
    return other

@pytest.fixture
def record(client,user):
    response=client.post("/api/v1/questions/",json={"title":"q1", "subject": "math", "user_id": user.id})
    assert response.status_code == 201
    question_id=response.json()["id"]
    
    response=client.post("/api/v1/learning_records/",
            json={"question_id": question_id, "result": True, "duration": 10}
        )
    assert response.status_code == 201
    return response.json()

@pytest.fixture
def auth_headers(client):
    client.post("/api/v1/users/", json={"username": "rayo", "email": "rayo@example.com", "password": "password123"})
    response = client.post("/api/v1/auth/login", data={"username": "rayo@example.com", "password": "password123"})
    token=response.json()["access_token"]
    return {"Authorization":f"Bearer {token}"}