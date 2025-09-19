from typing import List

from model.session_model import Session
from db import SessionStore


class SessionRepository:
    def __init__(self, session_db: SessionStore):
        self.session_db = session_db

    def add(self, session: Session) -> None:
        self.session_db.add(session)

    def get_all(self) -> List[Session]:
        return self.session_db.get_all()

    def count(self) -> int:
        return self.session_db.count()

    def get(self, session_id: int) -> Session | None:
        return self.session_db.get(session_id)
