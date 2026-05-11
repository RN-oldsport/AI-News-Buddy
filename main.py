from fastapi_offline import FastAPIOffline
from sqlalchemy import create_engine
from conf import sqlalchemy_database_url

from routers.chat import router as chat_router


engine = create_engine(sqlalchemy_database_url)

app = FastAPIOffline()

app.include_router(chat_router)

