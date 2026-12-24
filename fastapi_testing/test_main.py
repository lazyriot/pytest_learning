from fastapi.testclient import TestClient
from main import app
import pytest
@pytest.fixture
def client():
    return TestClient(app) 

def test_greet(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"message": "hello"}

def test_prod(client):
    response = client.get("/products/5")
    assert response.status_code == 200
    assert response.json()["product_id"] == 5
    

def test_invalid_prod(client):
    response = client.get("/products/abc")
    assert response.status_code == 422