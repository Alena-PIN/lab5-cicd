import pytest
from fastapi.testclient import TestClient

from src.main import app
from src.routers import user as user_router_module

client = TestClient(app)


@pytest.fixture(autouse=True)
def reset_db():
    user_router_module.USERS_DB.clear()
    user_router_module.USERS_DB[1] = {
        "id": 1,
        "username": "alice",
        "email": "alice@example.com",
    }
    user_router_module.NEXT_ID = 2
    yield


def test_get_existed_user():
    response = client.get("/users/1")
    assert response.status_code == 200
    assert response.json() == {
        "id": 1,
        "username": "alice",
        "email": "alice@example.com",
    }


def test_get_non_existed_user():
    response = client.get("/users/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "User not found"


def test_create_user():
    payload = {"username": "bob", "email": "bob@example.com"}
    response = client.post("/users/", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["id"] == 2
    assert data["username"] == "bob"
    assert data["email"] == "bob@example.com"


def test_update_user():
    payload = {"username": "alice_updated"}
    response = client.put("/users/1", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert data["username"] == "alice_updated"
    assert data["email"] == "alice@example.com"


def test_delete_user():
    response = client.delete("/users/1")
    assert response.status_code == 204

    check_response = client.get("/users/1")
    assert check_response.status_code == 404