from fastapi import APIRouter, Depends, HTTPException, status

from dependencies import get_message_service, get_session_service
from model.session_model import Session, SessionRequest
from service.message_service import MessageService
from service.session_service import SessionService

router = APIRouter(prefix="/sessions", tags=["session"])


@router.post("/", status_code=201, response_model=Session)
def create_session(
    session_request: SessionRequest,
    session_service: SessionService = Depends(get_session_service),
    message_service: MessageService = Depends(get_message_service)
):
    session = session_service.create_session(session_request.session_user)
    if session is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="session_user cannot be empty or null",
        )
    message_service.add_message(session_id=session.session_id)
    return session
