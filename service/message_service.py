from model.message_model import Message
from repository.message_repository import MessageRepository


class MessageService:
    def __init__(self, message_repository: MessageRepository):
        self.message_repository = message_repository

    def add_message(self, session_id: int, message: Message | None = None) -> None:
        self.message_repository.add(session_id, message)

    def get_messages(self, session_id: int) -> list[Message] | None:
        return self.message_repository.get(session_id)
