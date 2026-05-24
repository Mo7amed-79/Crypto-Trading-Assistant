from app.services.coin_gecko import CoinGeckoClient
from app.models.market import Price


def fetch_market() -> list[Price]:
    client = CoinGeckoClient()
    prices = client.get_prices(['bitcoin', 'ethereum'])
    return prices
