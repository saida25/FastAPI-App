from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello World"}

def test_item_creation():
    test_item = {"name": "Phone", "price": 599.99}
    response = client.post("/items/", json=test_item)
    assert response.status_code == 200
    assert response.json()["item_name"] == "Phone"