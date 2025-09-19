from fastapi import APIRouter

from controller.session_controller import router as session_router
from controller.message_controller import router as message_router

router = APIRouter()

router.include_router(session_router)
router.include_router(message_router)
