from pydantic import BaseModel

class ChatRequest(BaseModel):
    request: str