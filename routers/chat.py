from fastapi import APIRouter
from starlette import status

from database import db_dependency
from schemas.ChatRequest import ChatRequest
from services.ai_services import send_to_ai

router = APIRouter()

