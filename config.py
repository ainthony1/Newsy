import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

NEWS_API_KEY = os.getenv("NEWS_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
DISCORD_WEBHOOK_URL = os.getenv("DISCORD_WEBHOOK_URL")
SEARCH_KEYWORDS = os.getenv("SEARCH_KEYWORDS", "crypto,bitcoin,ethereum").split(",")

if not NEWS_API_KEY:
    print("Warning: NEWS_API_KEY is not set in .env")

if not GEMINI_API_KEY:
    print("Warning: GEMINI_API_KEY is not set in .env")

if not DISCORD_WEBHOOK_URL:
    print("Warning: DISCORD_WEBHOOK_URL is not set in .env")
