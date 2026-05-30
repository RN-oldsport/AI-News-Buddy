from sqlalchemy.orm import Session

from models.news_chunk_embedding import NewsChunkEmbedding
from services.ai_services import client, send_ai_messages


def chunk(text: str, chunk_size=500) -> list[str]:

    return [text[i:i+chunk_size] for i in range(0, len(text), chunk_size)]


async def get_embedding(text: str) -> list[float]:

    response = await client.embeddings.create(input=text,
                                        model="text-embedding-3-small")
    return response.data[0].embedding



async def save_chunks_embeddings(db: Session, full_text: str, news_id: int):

    chunks = chunk(full_text)

    for this_chunk in chunks:
        embedded_vector = await get_embedding(this_chunk)
        news_chunk = NewsChunkEmbedding(news_id=news_id,
                                        chunk_text=this_chunk,
                                        embedding=embedded_vector
                                        )
        db.add(news_chunk)
    db.commit()


async def retrieve_relevant_chunks(db: Session,
                             news_id: int,
                             user_question: str) -> list[str]:

    question_vector = await get_embedding(user_question)

    relevant_chunks = db.query(NewsChunkEmbedding).filter(
        NewsChunkEmbedding.news_id == news_id
    ).order_by(
        NewsChunkEmbedding.embedding.l2_distance(question_vector)
    ).limit(3).all()

    return [this_chunk.chunk_text for this_chunk in relevant_chunks]


async def prepare_prompt(db: Session, news_id: int, user_question: str) -> list[dict]:

    context_list = await retrieve_relevant_chunks(db, news_id, user_question)

    context_text = "\n---\n".join(context_list)

    system_prompt = """
        شما یک رفیق خبری برای خبر رسانی به کاربر، فقط بر اساس اخبار و سوالات کاربر هستید.
        بر اساس اطلاعاتی که در کانتکست زیر آمده است به سوال کاربر پاسخ دهید.
        مثل یک انسان آگاه صحبت کن، نه که طوطی وار متن رو برای کاربر بنویسی، بلکه علاوه بر اون تحلیل داشته باش.
        کوتاه و مختصر صحبت کن و فقط به سوال کاربر بپرداز، نه حاشیه.
        اگر جواب در کانتکست نیست، بگویید "اطلاعاتی در این باره توی خبر نیومده."
        """

    user_prompt = f"کانتکست:\n{context_text}\n\nسوال کاربر: {user_question}"

    final_message = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]

    return final_message


async def answer_question(db: Session, news_id: int, user_question: str) -> str:

    prompt = await prepare_prompt(db, news_id, user_question)

    ai_response = await send_ai_messages(prompt)

    return ai_response