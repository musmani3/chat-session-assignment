from unittest.mock import MagicMock

import pytest

from db import SessionStore
from repository.session_repository import SessionRepository
from service.session_service import SessionService


@pytest.fixture
def session_service():
    session_repository = SessionRepository(SessionStore())
    session_service = SessionService(session_repository)
    return session_service


def test_create_session(session_service):
    session_service.session_repository.add = MagicMock(return_value=None)
    session_service.session_repository.count = MagicMock(return_value=1)
    session = session_service.create_session(session_user=" aB C  ")
    session_service.session_repository.add.assert_called_once()
    assert session.session_user == "ab c"
    assert session.session_id == 2
    assert type(session.session_id) is int
    assert session.created_at is not None
    assert type(session.created_at) is str


def test_create_session_with_invalid_session(session_service):
    session_service.session_repository.add = MagicMock(return_value=None)
    session_service.session_repository.count = MagicMock(return_value=1)
    session = session_service.create_session(session_user="  ")
    session_service.session_repository.add.assert_not_called()
    assert session is None


def test_create_session_with_empty_session(session_service):
    session_service.session_repository.add = MagicMock(return_value=None)
    session_service.session_repository.count = MagicMock(return_value=1)
    session = session_service.create_session(session_user=None)
    session_service.session_repository.add.assert_not_called()
    assert session is None
