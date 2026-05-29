from sqlalchemy.orm import Session
from sqlalchemy import text

from models.news_db_model import News
from schemas.news_schema import NewsSchema, NewsUpdate


def save_news(db: Session, news_list: list[NewsSchema]):
    for news in news_list:
        news_obj = News(**news.model_dump())

        db.add(news_obj)
        db.commit()
        db.refresh(news_obj)

    return news_obj


def get_news_by_id(db, news_id):
    news = db.query(News).filter(News.id == news_id).first()
    return news

def update_news(db: Session, updated_news_db: News):
    db.commit()
    db.refresh(updated_news_db)

    return updated_news_db

def delete_news(db, news_id):
    pass

def delete_all_news(db):
    db.query(News).delete()
    db.execute(text("TRUNCATE TABLE news RESTART IDENTITY"))
    db.commit()
