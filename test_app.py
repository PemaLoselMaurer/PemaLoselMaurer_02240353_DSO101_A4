import pytest
from app import app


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
    assert "message" in data


def test_health_route(client):
    response = client.get("/health")
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "healthy"


def test_about_route(client):
    response = client.get("/about")
    assert response.status_code == 200
    data = response.get_json()
    assert "name" in data
    assert "version" in data


def test_invalid_route(client):
    response = client.get("/nonexistent")
    assert response.status_code == 404
