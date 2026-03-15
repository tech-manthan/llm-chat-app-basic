from groq import Groq

from functools import lru_cache

from src.config.config import get_settings


class ChatService:
    def __init__(self):
        settings = get_settings()
        self.client = Groq(api_key=settings.groq_api_key)

    async def get_reply(self, message: str) -> str:
        response = self.client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": message},
            ],
        )
        return response.choices[0].message.content


@lru_cache
def get_chat_service() -> ChatService:
    return ChatService()
