from datetime import datetime as dt

from sqlalchemy import Column, Integer, String, DateTime

from core.database import Base

class Chat(Base):
    __tablename__ = "chats"

    id = Column(Integer, primary_key=True, index=True)
    user_message = Column(String, nullable=True, default="سلام. خودتو معرفی کن")
    ai_response = Column(String, nullable=True)
    created_at = Column(DateTime, default=dt.now)