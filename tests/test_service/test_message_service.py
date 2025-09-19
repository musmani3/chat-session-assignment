from unittest.mock import MagicMock

import pytest

from db import MessageStore
from model.message_model import Message, Role
from repository.message_repository import MessageRepository
from service.message_service import MessageService


@pytest.fixture
def message_service():
    message_repository = MessageRepository(MessageStore())
    return MessageService(message_repository)


def test_add_message(message_service):
    message_service.message_repository.add = MagicMock(return_value=None)
    session_id = 1
    message = Message(role=Role.USER, content="Hello")
    message_service.add_message(session_id, message)
    message_service.message_repository.add.assert_called_once_with(session_id, message)


def test_invalid_role(message_service):
    with pytest.raises(ValueError):
        message_service.message_repository.add = MagicMock(return_value=None)
        session_id = 1
        message = Message(role="invalid_role", content="Hello")
        message_service.add_message(session_id, message)
        message_service.message_repository.add.assert_not_called()


def test_get_messages(message_service):
    session_id = 1
    messages = [
        Message(role=Role.USER, content="Hello"),
        Message(role=Role.ASSISTANT, content="Hi there!"),
    ]
    message_service.message_repository.get = MagicMock(return_value=messages)
    result = message_service.get_messages(session_id)
    assert result == messages
    message_service.message_repository.get.assert_called_once_with(session_id)


