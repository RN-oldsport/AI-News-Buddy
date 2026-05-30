from fastapi import APIRouter

from core.database import db_dependency
from crud.news_crud import save_news, delete_all_news, get_news_by_id, update_news
from schemas.ChatRequest import ChatRequest
from schemas.ChatResponse import ChatResponse

from services.rss_collector_services import get_head_news

from services.scrape_news_text_services import extract_news_text
from services.chunk_embeddings_services import save_chunks_embeddings, answer_question

from crud.chat_crud import save_chat


router = APIRouter()

@router.post("/news/sync")
def load_news(db: db_dependency):

    head_news = get_head_news(2)

    delete_all_news(db)

    save_news(db, head_news)

    return head_news

@router.post("/news/{news_id}/extract")
async def get_full_text(db: db_dependency, news_id: int):

    news_db = get_news_by_id(db, news_id)
    url = news_db.link

    full_text = extract_news_text(url)

    await save_chunks_embeddings(db, full_text, news_id)

    news_db.full_text = full_text

    update_news(db, news_db)

    return full_text


@router.post("/news/{news_id}/answer")
async def answer_based_on_news(db: db_dependency, news_id: int, user_question: str) -> str:

    ai_response = await answer_question(db, news_id, user_question)

    ai_response_chat = ChatResponse(response=ai_response)
    user_question_chat = ChatRequest(request=user_question)

    save_chat(db, user_question_chat, ai_response_chat)

    return ai_response