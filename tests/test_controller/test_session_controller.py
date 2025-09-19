from unittest.mock import MagicMock

import pytest
from fastapi.testclient import TestClient

from dependencies import get_message_service, get_session_service
from main import app
from model.session_model import Session

session = Session(session_user="abc", session_id=2, created_at="2023-10-01T12:00:00Z")


def get_mock():
    mock_service = MagicMock()
    mock_service.create_session.return_value = session
    mock_service.add_message.return_value = None
    return mock_service


@pytest.fixture
def client():
    return TestClient(app)


def test_create_session_route_exists(client):
    response = client.post("/sessions")
    assert response.status_code != 404


def test_session_created_successfully(client):
    mock_service = get_mock()
    app.dependency_overrides[get_session_service] = lambda: mock_service
    app.dependency_overrides[get_message_service] = lambda: mock_service
    response = client.post("/sessions", json={"session_user": "abc"})
    assert response.status_code == 201
    assert response.json() == {
        "session_id": 2,
        "session_user": "abc",
        "created_at": "2023-10-01T12:00:00Z",
    }
    app.dependency_overrides = {}


def test_session_empty_user_name(client):
    response = client.post("/sessions", json={"session_user": " "})
    assert response.status_code == 400
    assert response.json() == {"detail": "session_user cannot be empty or null"}


def test_message_initialized_on_session_creation(client):
    mock_service = get_mock()
    app.dependency_overrides[get_session_service] = lambda: mock_service
    app.dependency_overrides[get_message_service] = lambda: mock_service
    response = client.post("/sessions", json={"session_user": "abc"})
    assert response.status_code == 201
    mock_service.create_session.assert_called_once_with("abc")
    mock_service.add_message.assert_called_once_with(session_id=2)
    app.dependency_overrides = {}
