from fastapi_offline import FastAPIOffline
from database import engine

from routers.chat import router as chat_router
from models import chat_db_model as models

models.Base.metadata.create_all(bind=engine)

app = FastAPIOffline()

app.include_router(chat_router)

