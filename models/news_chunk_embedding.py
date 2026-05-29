from sqlalchemy import Column, Integer, String, Text, ForeignKey
from pgvector.sqlalchemy import Vector

from core.database import Base


class NewsChunkEmbedding(Base):
    __tablename__ = 'news_chunk_embedding'

    id = Column(Integer, primary_key=True, index=True)
    news_id = Column(Integer, ForeignKey('news.id'))
    chunk_text = Column(Text)
    embedding = Column(Vector(1536))
