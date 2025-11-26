import time
import schedule
from news_service import NewsService
from llm_service import LLMService
from discord_service import DiscordService
from market_service import MarketService
import datetime

def job():
    print(f"[{datetime.datetime.now()}] Starting scheduled job...")
    
    # 1. Fetch Market Data
    market_service = MarketService()
    print("Fetching market data...")
    market_data = market_service.get_crypto_prices()

    # 2. Fetch News
    news_service = NewsService()
    print("Fetching news...")
    news_items = news_service.fetch_news_last_hour()
    print(f"Found {len(news_items)} articles.")
    
    if not news_items:
        print("No news to report.")
        return

    # 3. Generate Report
    llm_service = LLMService()
    print("Generating report with LLM...")
    report = llm_service.generate_report(news_items, market_data)
    
    # 4. Send to Discord
    discord_service = DiscordService()
    print("Sending report to Discord...")
    discord_service.send_report(report, news_items, market_data)
    
    print(f"[{datetime.datetime.now()}] Job complete.")

def main():
    print("Newsy Bot Started.")
    print("Scheduling job to run every hour...")
    
    # Run immediately on startup for testing
    job()
    
    # Schedule every hour
    schedule.every(1).hours.do(job)
    
    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()
