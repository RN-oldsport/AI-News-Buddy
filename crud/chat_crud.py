from sqlalchemy.orm import Session

from schemas.ChatRequest import ChatRequest
from schemas.ChatResponse import ChatResponse
from models.chat_db_model import Chat


def save_chat(db: Session,
              req_data: ChatRequest,
              res_data: ChatResponse):

    new_chat_db = Chat(
        user_message = req_data.request,
        ai_response = res_data.response
    )

    db.add(new_chat_db)

    db.commit()
    db.refresh(new_chat_db)

    return new_chat_db