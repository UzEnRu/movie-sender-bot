import json
import os

MOVIE_DATA_PATH = os.path.join("data", "movies.json")

async def get_movie_by_number(number: str):
    try:
        with open(MOVIE_DATA_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data.get(number)
    except Exception as e:
        print(f"❌ JSON error: {e}")
        return None
