from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_user():
    payload = {
        "username": "alice",
        "email": "alice@example.com",
        "password": "strongpassword"
    }
    r = client.post("/users/", json=payload)
    assert r.status_code == 201

def test_create_user_duplicate_email():
    payload = {
        "username": "bob",
        "email": "alice@example.com",  # Same email as above
        "password": "strongpassword"
    }
    r = client.post("/users/", json=payload)
    assert r.status_code == 400
    assert "Email already registered" in r.json()["detail"]
