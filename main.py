from fastapi_offline import FastAPIOffline
from core.database import engine
import uvicorn

from routers.chat import router as chat_router
from routers.news import router as news_router

from models import chat_db_model as chats
from models import news_db_model as news

chats.Base.metadata.create_all(bind=engine)
news.Base.metadata.create_all(bind=engine)

app = FastAPIOffline()

app.include_router(chat_router)
app.include_router(news_router)

if __name__ == "__main__":
    uvicorn.run("main:app", reload=False)

