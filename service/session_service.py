from datetime import datetime, timezone

from model.session_model import Session
from repository.session_repository import SessionRepository


class SessionService:
    def __init__(self, session_repository: SessionRepository):
        self.session_repository = session_repository

    def create_session(self, session_user: str) -> Session | None:
        if not session_user or not session_user.strip():
            return None
        session = Session(
            session_user=session_user.strip().casefold(),
            session_id=self.session_repository.count() + 1,
            created_at=datetime.now(timezone.utc).isoformat(),
        )
        self.session_repository.add(session)
        return session

    def get_session(self, session_id: int) -> Session | None:
        return self.session_repository.get(session_id)
