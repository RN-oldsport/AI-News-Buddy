from fastapi import APIRouter
from pydantic import Field
from starlette import status

from database import db_dependency
from schemas.ChatRequest import ChatRequest
from schemas.ChatResponse import ChatResponse
from services.ai_services import send_to_ai
from crud import save_chat

router = APIRouter()

@router.post("/chat", status_code=status.HTTP_201_CREATED)
async def send_message(db: db_dependency, message: ChatRequest = Field(min_length=3)):

    temp = await send_to_ai(message.request)

    response = ChatResponse(temp)

    save_chat(db, message, response)

    return response
