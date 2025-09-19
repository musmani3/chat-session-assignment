from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException, Path, Query
from starlette import status

from dependencies import get_message_service, get_session_service
from model.message_model import Message, Role

router = APIRouter(prefix="/sessions/{session_id}", tags=["messages"])


@router.post("/messages", status_code=201)
def add_message_to_session(
    session_id: int,
    message: Message,
    message_service=Depends(get_message_service),
    session_service=Depends(get_session_service),
):
    """
    Add a message to a specific session.
    """
    if session_id is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)
    session = session_service.get_session(session_id)
    if session is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Session not found"
        )
    message_service.add_message(session_id, message)


@router.get("/messages", status_code=200, response_model=List[Message])
def get_messages_from_session(
    session_id: int = Path(description="The ID of the session"),
    role: Optional[str] = Query(None, description="Filter messages by role"),
    message_service=Depends(get_message_service)
):
    """
    Retrieve all messages from a specific session.
    """
    if session_id is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)
    messages = message_service.get_messages(session_id)
    if messages is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Messages not found"
        )
    if role is None:
        return messages
    return [msg for msg in messages if msg.role.value == role]
