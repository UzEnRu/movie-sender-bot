from aiogram import Router
from aiogram.types import Message
from aiogram.filters import CommandStart

router = Router()

@router.message(CommandStart())
async def start_handler(message: Message):
    await message.answer("🎬 Assalomu alaykum! Raqam yuboring, men sizga shu raqamga tegishli kinoni yuboraman.")
