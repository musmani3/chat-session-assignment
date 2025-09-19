from pydantic import BaseModel
from enum import Enum


class Role(Enum):
    USER = "user"
    ASSISTANT = "assistant"


class Message(BaseModel):
    role: Role
    content: str


class MessageRequest(BaseModel):
    session_id: int
