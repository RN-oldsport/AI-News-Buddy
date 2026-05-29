import openai
from sqlalchemy.orm import Session

from models.news_chunk_embedding import NewsChunkEmbedding


def chunk(text: str, chunk_size=500) -> list[str]:

    return [text[i:i+chunk_size] for i in range(0, len(text), chunk_size)]


def get_embedding(text: str) -> list[float]:

    response = openai.embeddings.create(input=text,
                                        model="text-embedding-3-small")
    return response.data[0].embedding



def save_chunks_embeddings(db: Session, full_text: str, news_id: int):

    chunks = chunk(full_text)

    for this_chunk in chunks:
        embedded_vector = get_embedding(this_chunk)
        news_chunk = NewsChunkEmbedding(news_id, this_chunk, embedded_vector)
        db.add(news_chunk)
    db.commit()


def retrieve_relevant_chunks(db: Session,
                             news_id: int,
                             user_question: str) -> list[str]:

    question_vector = get_embedding(user_question)

    relevant_chunks = db.query(NewsChunkEmbedding).filter(
        NewsChunkEmbedding.news_id == news_id
    ).order_by(
        NewsChunkEmbedding.embedding.l2_distance(question_vector)
    ).limit(3).all()

    return [this_chunk.chunk_text for this_chunk in relevant_chunks]