from sqlalchemy import Column, String, DateTime, Integer, Text

from core.database import Base


class News(Base):
    __tablename__ = 'news'

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    summary = Column(String)
    link = Column(String)
    pub_date = Column(DateTime)
    full_text = Column(Text, nullable=True)