from fastapi import Depends

from repository.message_repository import MessageRepository
from repository.session_repository import SessionRepository
from service.message_service import MessageService
from service.session_service import SessionService
from db import MessageStore, SessionStore


def get_session_store():
    db = SessionStore()
    return db


def get_session_repository(db: SessionStore = Depends(get_session_store)):
    return SessionRepository(db)


def get_session_service(
    repository: SessionRepository = Depends(get_session_repository),
):
    return SessionService(repository)


def get_message_store():
    db = MessageStore()
    return db


def get_message_repository(db: MessageStore = Depends(get_message_store)):
    return MessageRepository(db)


def get_message_service(
    message_repository: MessageRepository = Depends(get_message_repository),
):
    return MessageService(message_repository)
