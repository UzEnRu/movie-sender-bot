from aiogram import Router, F, Bot
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton
from bot.config import CHANNEL_IDS
from bot.handlers.subscription import get_unsubscribed_channels
from bot.services.movie_service import get_movie_by_number

router = Router()

@router.message(F.text.regexp(r"^\d+$"))
async def number_handler(message: Message, bot: Bot):
    user_id = message.from_user.id

    # Faqat obuna bo‘lmagan kanallarni aniqlaymiz
    not_joined = await get_unsubscribed_channels(user_id, bot, CHANNEL_IDS)

    if not_joined:
        # Tugmalarni yasaymiz
        buttons = [
            [InlineKeyboardButton(text=f"👉 {(await bot.get_chat(ch)).title}", url=f"https://t.me/{(await bot.get_chat(ch)).username}")]
            for ch in not_joined
        ]
        keyboard = InlineKeyboardMarkup(inline_keyboard=buttons)

        await message.answer(
            "⛔ Davom etish uchun quyidagi kanallarga a'zo bo'ling:",
            reply_markup=keyboard
        )
        return

    # Obuna bo‘lgan — kino raqami bo‘yicha yuboramiz
    number = message.text.strip()
    movie = await get_movie_by_number(number)

    if movie:
        await message.answer_video(
            video=movie['file_id'],
            caption=movie['title']
        )
    else:
        await message.answer("❌ Bu raqamga mos kino topilmadi.")
