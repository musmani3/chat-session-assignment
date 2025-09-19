from pydantic import BaseModel


class SessionRequest(BaseModel):
    session_user: str


class Session(BaseModel):
    session_id: int
    session_user: str
    created_at: str
