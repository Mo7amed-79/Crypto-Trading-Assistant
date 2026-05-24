from app.services.news_api import NewsApiClient
from app.models.news import NewsItem


def fetch_news() -> list[NewsItem]:
    client = NewsApiClient()
    items = client.get_latest(query='cryptocurrency', limit=10)
    return items
