from unittest.mock import MagicMock

import pytest

from db import MessageStore
from model.message_model import Message, Role
from repository.message_repository import MessageRepository


@pytest.fixture
def message_repository():
    message_store = MessageStore()
    return MessageRepository(message_store)


def test_message_added_to_store(message_repository):
    message_repository.message_store.add = MagicMock(return_value=None)
    message = Message(role=Role.USER, content="Hello")
    message_repository.add(session_id=1, message=message)
    message_repository.message_store.add.assert_called_once_with(1, message)


def test_get_messages_from_store(message_repository):
    messages = [
        Message(role=Role.USER, content="Hello"),
        Message(role=Role.ASSISTANT, content="Hi there!"),
    ]
    message_repository.message_store.get = MagicMock(return_value=messages)
    result = message_repository.get(session_id=1)
    message_repository.message_store.get.assert_called_once_with(1)
    assert result == messages
