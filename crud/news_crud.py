from sqlalchemy.orm import Session

from models.news_db_model import News


def save_news(db: Session, news_dict: dict):
    for news in news_dict:
        news_obj = News(**news)

        db.add(news_obj)
        db.commit()
        db.refresh(news_obj)


def get_news(db, news_id):
    pass

def delete_news(db, news_id):
    pass

def delete_all_news(db):
    pass