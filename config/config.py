import os
from dotenv import load_dotenv

load_dotenv()

COINGECKO_BASE = os.getenv("COINGECKO_BASE") or "https://api.coingecko.com/api/v3"
NEWSAPI_KEY = os.getenv("NEWSAPI_KEY")
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# ضفنا السطرين دول
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")