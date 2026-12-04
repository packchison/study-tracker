from fastapi.testclient import TestClient
from app.main import app

client=TestClient(app)

def test_health():
    response=client.get("/health")
    assert response.status_code==200
    assert response.json()=={"status":"ok"}

def test_check_json():
    response=client.get("/")
    assert response.status_code==200
    assert response.json()=={
        "name":app.title,
        "version":app.version
    }