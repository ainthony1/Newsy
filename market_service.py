import requests

class MarketService:
    def __init__(self):
        self.base_url = "https://api.coingecko.com/api/v3/simple/price"

    def get_crypto_prices(self):
        """Fetches current prices for major cryptos."""
        params = {
            'ids': 'bitcoin,ethereum,solana',
            'vs_currencies': 'usd',
            'include_24hr_change': 'true'
        }
        
        try:
            response = requests.get(self.base_url, params=params)
            response.raise_for_status()
            data = response.json()
            
            # Format data nicely
            prices = {}
            for coin in ['bitcoin', 'ethereum', 'solana']:
                if coin in data:
                    price = data[coin]['usd']
                    change = data[coin]['usd_24h_change']
                    prices[coin] = {
                        'price': price,
                        'change': change
                    }
            return prices
        except Exception as e:
            print(f"Error fetching market data: {e}")
            return {}
