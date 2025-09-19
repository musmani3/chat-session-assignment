from typing import List

from db import MessageStore
from model.message_model import Message


class MessageRepository:
    def __init__(self, message_store: MessageStore):
        self.message_store = message_store

    def add(self, session_id: int, message: Message | None = None) -> None:
        self.message_store.add(session_id, message)

    def get(self, session_id: int) -> List[Message] | None:
        return self.message_store.get(session_id)
