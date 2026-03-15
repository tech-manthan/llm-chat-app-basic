from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.features.chat.route import chat_router
from src.config.config import get_settings

app = FastAPI()

settings = get_settings()

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def checkHealth():
    return {"status": "ok"}


app.include_router(chat_router, prefix="/chat")
