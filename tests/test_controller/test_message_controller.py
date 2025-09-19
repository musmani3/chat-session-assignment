from unittest.mock import MagicMock

import pytest
from fastapi.testclient import TestClient

from dependencies import get_message_service, get_session_service
from main import app
from model.message_model import Message
from model.session_model import Session


def get_mock():
    mock_service = MagicMock()
    mock_service.add_message.return_value = None
    mock_service.get_session.return_value = Session(
        session_id=1, session_user="test_user", created_at="2023-01-01T00:00:00Z"
    )
    return mock_service


@pytest.fixture
def client():
    return TestClient(app)


def test_get_message_route_exists(client):
    mock_service = get_mock()
    app.dependency_overrides[get_session_service] = lambda: mock_service
    app.dependency_overrides[get_message_service] = lambda: mock_service
    response = client.get("/sessions/1/messages")
    assert response.status_code != 404
    app.dependency_overrides = {}


def test_post_message_success(client):
    mock_service = get_mock()
    app.dependency_overrides[get_session_service] = lambda: mock_service
    app.dependency_overrides[get_message_service] = lambda: mock_service
    response = client.post(
        "/sessions/1/messages", json={"role": "user", "content": "Hello"}
    )
    assert response.status_code == 201
    app.dependency_overrides = {}


def test_post_message_unauthorized(client):
    response = client.post(
        "/sessions//messages", json={"role": "user", "content": "Hello"}
    )
    assert response.status_code == 404


def test_post_message_session_not_found(client):
    mock_service = get_mock()
    mock_service.get_session.return_value = None
    app.dependency_overrides[get_session_service] = lambda: mock_service
    app.dependency_overrides[get_message_service] = lambda: mock_service
    response = client.post(
        "/sessions/999/messages", json={"role": "user", "content": "Hello"}
    )
    assert response.status_code == 404
    assert response.json() == {"detail": "Session not found"}
    app.dependency_overrides = {}


def test_invalid_role_in_message(client):
    response = client.post(
        "/sessions/1/messages", json={"role": "invalid_role", "content": "Hello"}
    )
    assert response.status_code == 422


def test_get_messages_success(client):
    mock_service = get_mock()
    mock_service.get_messages.return_value = [
        {"role": "user", "content": "Hello"},
        {"role": "assistant", "content": "Hi there!"},
    ]
    app.dependency_overrides[get_message_service] = lambda: mock_service
    response = client.get("/sessions/1/messages")
    assert response.status_code == 200
    assert response.json() == [
        {"role": "user", "content": "Hello"},
        {"role": "assistant", "content": "Hi there!"},
    ]
    app.dependency_overrides = {}


def test_get_messages_unauthorized(client):
    response = client.get("/sessions//messages")
    assert response.status_code == 404


def test_get_messages_session_not_found(client):
    mock_service = get_mock()
    mock_service.get_messages.return_value = None
    app.dependency_overrides[get_message_service] = lambda: mock_service
    response = client.get("/sessions/999/messages")
    assert response.status_code == 404
    assert response.json() == {"detail": "Messages not found"}
    app.dependency_overrides = {}


def test_get_messages_filter(client):
    mock_service = get_mock()
    mock_service.get_messages.return_value = [
        Message(**{"role": "user", "content": "Hello"}),
        Message(**{"role": "assistant", "content": "Hi there!"}),
        Message(**{"role": "user", "content": "How are you?"}),
        Message(**{"role": "assistant", "content": "I'm good, thanks!"}),
        Message(**{"role": "user", "content": "What's the weather like?"}),
    ]
    app.dependency_overrides[get_message_service] = lambda: mock_service
    response = client.get("/sessions/1/messages?role=user")
    assert response.status_code == 200
    assert response.json() == [
        {"role": "user", "content": "Hello"},
        {"role": "user", "content": "How are you?"},
        {"role": "user", "content": "What's the weather like?"},
    ]
    app.dependency_overrides = {}


def test_get_messages_filter_no_match(client):
    mock_service = get_mock()
    mock_service.get_messages.return_value = [
        Message(**{"role": "user", "content": "Hello"}),
        Message(**{"role": "assistant", "content": "Hi there!"}),
    ]
    app.dependency_overrides[get_message_service] = lambda: mock_service
    response = client.get("/sessions/1/messages?role=admin")
    assert response.status_code == 200
    assert response.json() == []
    app.dependency_overrides = {}
