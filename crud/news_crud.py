from sqlalchemy.orm import Session

from models.news_db_model import News
from schemas.news_schema import NewsSchema


def save_news(db: Session, news_list: list[NewsSchema]):
    for news in news_list:
        news_obj = News(**news.model_dump())

        db.add(news_obj)
        db.commit()
        db.refresh(news_obj)


def get_news(db, news_id):
    pass

def delete_news(db, news_id):
    pass

def delete_all_news(db):
    pass