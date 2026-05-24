import httpx
from config.config import COINGECKO_BASE

def fetch_current_price(coin_id="bitcoin"):
    """
    سحب السعر الحالي ونسبة التغير في آخر 24 ساعة من CoinGecko
    """
    url = f"{COINGECKO_BASE}/simple/price"
    params = {
        "ids": coin_id,
        "vs_currencies": "usd",
        "include_24hr_change": "true"
    }
    
    try:
        with httpx.Client() as client:
            response = client.get(url, params=params)
            response.raise_for_status()
            data = response.json()
            
            return {
                "coin": coin_id,
                "price_usd": data[coin_id]['usd'],
                "change_24h_percent": round(data[coin_id]['usd_24h_change'], 2)
            }
    except Exception as e:
        print(f"CoinGecko API Error: {e}")
        return None