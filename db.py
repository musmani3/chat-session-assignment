from typing import List

from model.message_model import Message
from model.session_model import Session


class SessionStore:
    sessions: List[Session] = []

    def add(self, session: Session):
        self.sessions.append(session)

    def remove(self, session_id: int):
        self.sessions = [s for s in self.sessions if s.session_id != session_id]

    def get(self, session_id: int) -> Session | None:
        for session in self.sessions:
            if session.session_id == session_id:
                return session
        return None

    def get_all(self) -> List[Session]:
        return self.sessions

    def count(self) -> int:
        return len(self.sessions)


class MessageStore:
    messages: dict[int, List[Message]] = {}

    def add(self, session_id: int, message: Message | None):
        if session_id not in self.messages:
            self.messages[session_id] = []
        if message is not None:
            self.messages[session_id].append(message)

    def remove(self, session_id: int):
        if session_id in self.messages:
            del self.messages[session_id]

    def get(self, session_id: int) -> List[Message] | None:
        if session_id in self.messages:
            return self.messages[session_id]
        return None

    def count(self, session_id: int) -> int:
        if session_id in self.messages:
            return len(self.messages[session_id])
        return -1
