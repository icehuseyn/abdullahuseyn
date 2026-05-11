import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.database import Base, get_db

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


def test_create_product():
    response = client.post("/products", json={
        "name": "Test Product",
        "description": "A product for testing",
        "price": 29.99
    })
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Test Product"
    assert data["price"] == 29.99


def test_get_products():
    response = client.get("/products")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_update_product():
    # Create a product first
    create_response = client.post("/products", json={
        "name": "Old Name",
        "description": "Old description",
        "price": 10.0
    })
    product_id = create_response.json()["id"]

    # Update it
    response = client.put(f"/products/{product_id}", json={
        "name": "New Name",
        "description": "New description",
        "price": 19.99
    })
    assert response.status_code == 200
    assert response.json()["name"] == "New Name"
    assert response.json()["price"] == 19.99


def test_delete_product():
    # Create a product to delete
    create_response = client.post("/products", json={
        "name": "To Delete",
        "description": "Will be deleted",
        "price": 5.0
    })
    product_id = create_response.json()["id"]

    # Delete it
    response = client.delete(f"/products/{product_id}")
    assert response.status_code == 200
    assert response.json()["message"] == "Product deleted"