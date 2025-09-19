from datetime import datetime, timezone
from unittest.mock import MagicMock

import pytest

from model.session_model import Session
from repository.session_repository import SessionRepository
from db import SessionStore

session = Session(
    session_id=1,
    session_user="test",
    created_at=datetime.now(timezone.utc).isoformat(),
)

session_db = SessionStore()
session_db.add = MagicMock(return_value=None)
session_db.get_all = MagicMock(return_value=[session])
session_db.count = MagicMock(return_value=3)


@pytest.fixture
def session_repository():
    return SessionRepository(session_db)


def test_create_session(session_repository):
    session_repository.add(session)
    session_db.add.assert_called_once_with(session)


def test_get_all_sessions(session_repository):
    sessions = session_repository.get_all()
    session_db.get_all.assert_called_once()
    assert sessions == [session]


def test_count_sessions(session_repository):
    count = session_repository.count()
    session_db.count.assert_called_once()
    assert count == 3
