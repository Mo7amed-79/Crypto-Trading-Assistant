import httpx
from config.config import NEWSAPI_KEY

def fetch_latest_news(coin_name="bitcoin", limit=5):
    """
    سحب أحدث الأخبار المتعلقة بالعملة من NewsAPI
    """
    if not NEWSAPI_KEY:
        print("Error: NEWSAPI_KEY is missing in .env file")
        return None

    url = "https://newsapi.org/v2/everything"
    params = {
        "q": coin_name,
        "language": "en",
        "sortBy": "publishedAt",
        "pageSize": limit,
        "apiKey": NEWSAPI_KEY
    }
    
    try:
        with httpx.Client() as client:
            response = client.get(url, params=params)
            response.raise_for_status()
            data = response.json()
            
            # استخراج العناوين والمصادر فقط
            articles = data.get('articles', [])
            return [{"title": a['title'], "source": a['source']['name']} for a in articles]
            
    except Exception as e:
        print(f"NewsAPI Error: {e}")
        return None