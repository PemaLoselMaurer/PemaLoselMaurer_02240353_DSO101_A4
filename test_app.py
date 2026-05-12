import pytest
from app import app, notes, next_id


@pytest.fixture(autouse=True)
def clear_notes():
    import app as app_module
    app_module.notes.clear()
    app_module.next_id = 1
    yield


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_home():
    assert 1 + 1 == 2


def test_home_route(client):
    response = client.get("/")
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "running"


def test_get_notes_empty(client):
    response = client.get("/notes")
    assert response.status_code == 200
    assert response.get_json()["notes"] == []


def test_create_note(client):
    response = client.post("/notes", json={"title": "Test", "content": "Hello"})
    assert response.status_code == 201
    data = response.get_json()
    assert data["id"] == 1
    assert data["title"] == "Test"
    assert data["content"] == "Hello"


def test_create_note_missing_fields(client):
    response = client.post("/notes", json={"title": "Only title"})
    assert response.status_code == 400


def test_get_note_by_id(client):
    client.post("/notes", json={"title": "My Note", "content": "Some content"})
    response = client.get("/notes/1")
    assert response.status_code == 200
    assert response.get_json()["title"] == "My Note"


def test_get_note_not_found(client):
    response = client.get("/notes/999")
    assert response.status_code == 404


def test_delete_note(client):
    client.post("/notes", json={"title": "To Delete", "content": "bye"})
    response = client.delete("/notes/1")
    assert response.status_code == 200
    assert client.get("/notes/1").status_code == 404


def test_delete_note_not_found(client):
    response = client.delete("/notes/999")
    assert response.status_code == 404
