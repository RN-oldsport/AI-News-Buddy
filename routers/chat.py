from fastapi import APIRouter
from starlette import status

from core.database import db_dependency
from schemas.ChatRequest import ChatRequest
from schemas.ChatResponse import ChatResponse
from services.ai_services import send_to_ai
from crud.chat_crud import save_chat
from crud.news_crud import save_news
from services.rss_services import get_head_news

router = APIRouter()

@router.post("/chat", status_code=status.HTTP_201_CREATED)
async def send_message(db: db_dependency, message: ChatRequest):

    temp = await send_to_ai(message.request)

    response = ChatResponse(response=temp)

    save_chat(db, message, response)

    return response


@router.get("/load")
def load_news(db: db_dependency, head_news: dict):

    head_news = get_head_news()

    save_news(db, head_news)

    return head_news