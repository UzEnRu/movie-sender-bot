import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHANNEL_IDS = os.getenv("CHANNEL_IDS", "").split(",")
VIDEO_SOURCE_CHANNEL_ID= os.getenv("VIDEO_SOURCE_CHANNEL_ID")
