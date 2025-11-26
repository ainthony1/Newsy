import google.generativeai as genai
import config

class LLMService:
    def __init__(self):
        if config.GEMINI_API_KEY:
            genai.configure(api_key=config.GEMINI_API_KEY)
            self.model = genai.GenerativeModel('gemini-pro')
        else:
            self.model = None

    def generate_report(self, news_items, market_data=None):
        """Generates a research report based on a list of news items and market data."""
        if not self.model:
            return "Error: LLM API key not configured."

        if not news_items:
            return "No significant news found in the last hour."

        # Format market data for the prompt
        market_context = ""
        if market_data:
            market_context = "Current Market Prices:\n"
            for coin, data in market_data.items():
                price = data.get('price', 0)
                change = data.get('change', 0)
                market_context += f"- {coin.capitalize()}: ${price:,.2f} ({change:+.2f}%)\n"

        # Format news items for the prompt
        formatted_news = []
        for item in news_items:
            formatted_news.append(
                f"Source: {item['source']}\n"
                f"Title: {item['title']}\n"
                f"Time: {item['published_at']}\n"
                f"Summary: {item['description']}\n"
                f"Link: {item['url']}"
            )

        # Prepare the prompt
        news_text = "\n\n---\n\n".join(formatted_news)
        
        prompt = f"""
        You are an expert financial analyst specializing in crypto markets and equities.
        Below is a list of news articles from the last hour and current market prices.
        
        {market_context}
        
        Please generate a concise but detailed research report summarizing the key market movements and narratives.
        IMPORTANT: Ignore any articles that are not directly related to cryptocurrency, blockchain, stock markets, or major economic events.
        
        Structure your report as follows:
        1. **Market Sentiment**: A quick sentence on the overall vibe (Bullish/Bearish/Neutral).
        2. **Key Headlines**: Bullet points of the most important stories.
        3. **Analysis**: A brief paragraph connecting the dots - why does this matter?
        4. **Watchlist**: Any specific tokens or stocks mentioned that are volatile.
        
        Here is the news data:
        
        {news_text}
        """

        try:
            response = self.model.generate_content(prompt)
            return response.text
        except ValueError:
            # If the response was blocked by safety filters, response.text raises a ValueError
            if response.prompt_feedback:
                return f"Report generation blocked due to safety filters. Reason: {response.prompt_feedback}"
            return "Error: No content generated."
        except Exception as e:
            print(f"Error generating report: {e}")
            return "Error generating report due to API issue."
