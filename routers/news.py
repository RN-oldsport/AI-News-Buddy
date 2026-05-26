from fastapi import APIRouter

from core.database import db_dependency
from crud.news_crud import save_news, delete_all_news
from services.rss_collector_services import get_head_news

router = APIRouter()

@router.get("/load")
def load_news(db: db_dependency):

    head_news = get_head_news(2)

    delete_all_news(db)

    save_news(db, head_news)

    return head_news