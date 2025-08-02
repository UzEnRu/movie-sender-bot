import asyncio
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties

from bot.config import BOT_TOKEN, CHANNEL_IDS
from bot.handlers import start, message
from bot.middlewares.throttling import ThrottlingMiddleware
from bot.utils.helpers import parse_channel_ids

async def main():
    # ✅ parse_mode ogohlantiruvini to‘g‘rilandi
    bot = Bot(
        token=BOT_TOKEN,
        default=DefaultBotProperties(parse_mode="HTML")
    )
    dp = Dispatcher()

    # Middlewares
    dp.message.middleware(ThrottlingMiddleware())

    # Handlers
    dp.include_routers(
        start.router,
        message.router
    )

    print("✅ Bot ishga tushdi...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
