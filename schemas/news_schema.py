from datetime import datetime
from typing import Optional

from pydantic import BaseModel

class NewsSchema(BaseModel):
    title: str
    link: str
    summary: str
    pub_date: datetime
    full_text: Optional[str] = None