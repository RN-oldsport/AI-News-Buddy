from pydantic import BaseModel, Field

class ChatResponse(BaseModel):
    response: str  = Field(min_length=3)