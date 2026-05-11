import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.database import Base, get_db

# Use a separate in-memory DB for tests so real data is not affected
TEST_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(TEST_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db

Base.metadata.create_all(bind=engine)

client = TestClient(app)


def test_register_success():
    response = client.post("/register", json={
        "username": "testuser",
        "email": "test@example.com",
        "password": "testpass123"
    })
    assert response.status_code == 200
    assert response.json()["message"] == "User registered successfully"


def test_register_duplicate_username():
    # Register same user again — should return 400
    client.post("/register", json={
        "username": "duplicateuser",
        "email": "dup@example.com",
        "password": "pass123"
    })
    response = client.post("/register", json={
        "username": "duplicateuser",
        "email": "dup2@example.com",
        "password": "pass123"
    })
    assert response.status_code == 400
    assert "already exists" in response.json()["detail"]


def test_login_success():
    # Register first, then login
    client.post("/register", json={
        "username": "loginuser",
        "email": "login@example.com",
        "password": "mypassword"
    })
    response = client.post("/login", json={
        "username": "loginuser",
        "password": "mypassword"
    })
    assert response.status_code == 200
    assert "access_token" in response.json()
    assert response.json()["token_type"] == "bearer"


def test_login_wrong_password():
    client.post("/register", json={
        "username": "wrongpass_user",
        "email": "wp@example.com",
        "password": "correctpass"
    })
    response = client.post("/login", json={
        "username": "wrongpass_user",
        "password": "wrongpass"
    })
    assert response.status_code == 401


def test_login_nonexistent_user():
    response = client.post("/login", json={
        "username": "ghost_user",
        "password": "doesntmatter"
    })
    assert response.status_code == 401