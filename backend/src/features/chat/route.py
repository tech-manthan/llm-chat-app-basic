from fastapi import APIRouter, Depends

from .models import ChatRequest
from .service import ChatService, get_chat_service

chat_router = APIRouter()


@chat_router.post("/")
async def chat(req: ChatRequest, service: ChatService = Depends(get_chat_service)):
    reply = await service.get_reply(req.message)
    return {"reply": reply}


@chat_router.delete("/")
async def chat(service: ChatService = Depends(get_chat_service)):
    service.clear_history()
    return {}
