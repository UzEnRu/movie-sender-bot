import asyncio
import os
from aiogram import Bot
from aiogram.types import FSInputFile
from aiogram.enums import ParseMode

from bot.config import BOT_TOKEN, VIDEO_SOURCE_CHANNEL_ID


async def send_video_with_progress(file_path: str, caption: str):
    if not os.path.exists(file_path):
        print("❌ Fayl topilmadi.")
        return

    file_size = os.path.getsize(file_path)
    bot = Bot(token=BOT_TOKEN)

    try:
        sent_message = await bot.send_message(
            VIDEO_SOURCE_CHANNEL_ID,
            f"📤 Video yuklanmoqda...\n<b>Hajmi:</b> {round(file_size / (1024 * 1024), 2)} MB",
            parse_mode=ParseMode.HTML
        )

        video = FSInputFile(file_path)
        msg = await bot.send_video(
            chat_id=VIDEO_SOURCE_CHANNEL_ID,
            video=video,
            caption=caption,
            parse_mode=ParseMode.HTML,
            request_timeout=300
        )

        await sent_message.edit_text(
            f"✅ Yuborildi!\n<code>{msg.video.file_id}</code>",
            parse_mode=ParseMode.HTML
        )
        print(f"✅ file_id: {msg.video.file_id}")

    except Exception as e:
        print("❌ Xatolik:", e)

    finally:
        await bot.session.close()


if __name__ == "__main__":
    video_path = input("📂 Video fayl manzilini kiriting (masalan, /Users/leo/Desktop/video.mp4):\n> ").strip()
    caption = input("📝 Video uchun caption matnini kiriting:\n> ").strip()

    asyncio.run(send_video_with_progress(video_path, caption))
