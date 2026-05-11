from pydantic import BaseModel, Field

class ChatRequest(BaseModel):
    request: str = Field(min_length=3)