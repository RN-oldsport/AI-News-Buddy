from fastapi_offline import FastAPIOffline

from routers.chat import router as chat_router


app = FastAPIOffline()

app.include_router(chat_router)

