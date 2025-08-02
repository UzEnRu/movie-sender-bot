from aiogram import Bot
from aiogram.exceptions import TelegramBadRequest

# Foydalanuvchi qaysi kanallarga OBUNA EMAS — ro‘yxatini qaytaradi
async def get_unsubscribed_channels(user_id: int, bot: Bot, channel_ids: list[str]) -> list[str]:
    unsubscribed = []

    for ch_id in channel_ids:
        try:
            member = await bot.get_chat_member(chat_id=ch_id, user_id=user_id)
            if member.status not in ["member", "administrator", "creator"]:
                unsubscribed.append(ch_id)
        except TelegramBadRequest:
            # Kanal topilmasa yoki bot admin bo‘lmasa — xatolikdan saqlaymiz
            unsubscribed.append(ch_id)

    return unsubscribed
