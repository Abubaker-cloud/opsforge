import pytest
from app import create_app

@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client

def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"

def test_create_task(client):
    response = client.post(
        "/tasks",
        json={"title": "Learn Kubernetes"}
    )

    assert response.status_code == 201
    assert response.json["title"] == "Learn Kubernetes"

def test_get_tasks(client):
    client.post("/tasks", json={"title": "Learn Docker"})

    response = client.get("/tasks")

    assert response.status_code == 200
    assert len(response.json) == 1

def test_update_task(client):
    client.post("/tasks", json={"title": "Learn AWS"})

    response = client.put(
        "/tasks/1",
        json={"completed": True}
    )

    assert response.status_code == 200
    assert response.json["completed"] is True

def test_delete_task(client):
    client.post("/tasks", json={"title": "Learn Linux"})

    response = client.delete("/tasks/1")

    assert response.status_code == 200

def test_task_not_found(client):
    response = client.get("/tasks/999")

    assert response.status_code == 404
