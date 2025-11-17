import os
from dotenv import load_dotenv

load_dotenv()


BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID", 0))
YANDEX_API_KEY= os.getenv("YANDEX_API_KEY")
DATABASE_URL = os.getenv("DATABASE_URL" ,"sqlite:///db.sqlite3")