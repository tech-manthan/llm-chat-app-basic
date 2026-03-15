from groq import Groq

from functools import lru_cache

from src.config.config import get_settings


class ChatService:
    def __init__(self):
        settings = get_settings()
        self.client = Groq(api_key=settings.groq_api_key)
        self.history: list[dict[str, str]] = [
            {"role": "system", "content": "You are a helpful assistant."}
        ]

    async def get_reply(self, message: str) -> str:

        self.history.append({"role": "user", "content": message})

        response = self.client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=self.history,
        )

        reply = response.choices[0].message.content

        self.history.append({"role": "assistant", "content": reply})

        return reply

    def clear_history(self):
        self.history = [{"role": "system", "content": "You are a helpful assistant."}]


@lru_cache
def get_chat_service() -> ChatService:
    return ChatService()
