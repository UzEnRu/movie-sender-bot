from aiogram import BaseMiddleware
from aiogram.types import Message
from typing import Callable, Dict, Any
import asyncio

user_timestamps: Dict[int, float] = {}

class ThrottlingMiddleware(BaseMiddleware):
    def __init__(self, delay: float = 1.0):
        self.delay = delay
        super().__init__()

    async def __call__(self, handler: Callable, event: Message, data: Dict[str, Any]):
        user_id = event.from_user.id
        now = asyncio.get_event_loop().time()
        last_time = user_timestamps.get(user_id, 0)

        if now - last_time < self.delay:
            await event.answer("⚠️ Iltimos, biroz kuting...")
            return

        user_timestamps[user_id] = now
        return await handler(event, data)
