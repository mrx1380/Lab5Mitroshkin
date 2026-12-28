from fastapi.testclient import TestClient

from src.main import app

client = TestClient(app)
url = "/api/v1/user"


def test_get_existed_user():
    email = "i.i.ivanov@mail.com"
    result = client.get(url, params={"email": email})
    assert result.status_code == 200
    assert result.json() == {"id": 1, "name": "Ivan Ivanov", "email": email}


def test_get_unexisted_user():
    result = client.get(url, params={"email": "unknown@example.org"})
    assert result.status_code == 404
    assert result.json() == {"detail": "User not found"}


def test_create_user_with_valid_email():
    email = "mitroshkin@edu.mtuci.ru"
    user = {"name": "Митрошкин Андрей Александрович", "email": email}
    created = client.post(url, json=user)
    assert created.status_code == 201
    user_id = created.json()
    assert isinstance(user_id, int) and user_id > 0
    saved = client.get(url, params={"email": email})
    assert saved.status_code == 200
    assert saved.json() == {"id": user_id, **user}
    client.delete(url, params={"email": email})


def test_create_user_with_invalid_email():
    email = "p.p.petrov@mail.com"
    result = client.post(url, json={"name": "Andrey", "email": email})
    assert result.status_code == 409
    assert result.json()["detail"] == "User with this email already exists"
    saved = client.get(url, params={"email": email})
    assert saved.json()["name"] == "Petr Petrov"


def test_delete_user():
    email = "delete@example.org"
    created = client.post(url, json={"name": "Test", "email": email})
    assert created.status_code == 201
    deleted = client.delete(url, params={"email": email})
    assert deleted.status_code == 204
    assert deleted.content == b""
    result = client.get(url, params={"email": email})
    assert result.status_code == 404
