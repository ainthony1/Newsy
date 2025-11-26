import requests
from datetime import datetime, timedelta
import config

class NewsService:
    def __init__(self):
        self.api_key = config.NEWS_API_KEY
        self.base_url = "https://newsapi.org/v2/everything"

    def fetch_news_last_hour(self):
        """Fetches news articles from the last hour based on keywords."""
        if not self.api_key:
            return []

        # Calculate time range (last 1 hour)
        now = datetime.utcnow()
        one_hour_ago = now - timedelta(hours=1)
        
        # Format for NewsAPI (ISO 8601)
        from_param = one_hour_ago.strftime('%Y-%m-%dT%H:%M:%S')
        
        # Construct query
        query = " OR ".join(config.SEARCH_KEYWORDS)
        
        params = {
            'q': query,
            'from': from_param,
            'sortBy': 'publishedAt',
            'language': 'en',
            'apiKey': self.api_key,
            'pageSize': 20  # Limit to 20 articles to avoid overwhelming the LLM
        }

        try:
            response = requests.get(self.base_url, params=params)
            response.raise_for_status()
            data = response.json()
            
            articles = data.get('articles', [])
            
            # Return raw articles for processing
            processed_articles = []
            for article in articles:
                processed_articles.append({
                    'source': article.get('source', {}).get('name', 'Unknown'),
                    'title': article.get('title', 'No Title'),
                    'description': article.get('description', 'No Description'),
                    'url': article.get('url', ''),
                    'published_at': article.get('publishedAt', '')
                })
            
            return processed_articles

        except Exception as e:
            print(f"Error fetching news: {e}")
            return []
