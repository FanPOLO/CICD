from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "env" in response.json()


def test_create_todo():
    response = client.post("/todos?title=買咖啡")
    assert response.status_code == 200
    assert response.json()["title"] == "買咖啡"


def test_get_todos():
    response = client.get("/todos")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
