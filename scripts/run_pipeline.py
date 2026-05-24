import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.services.coin_gecko import fetch_current_price
from app.services.news_api import fetch_latest_news
from app.db.repositories import save_market_data, save_news_data
from app.ai.llm_client import analyze_market_data
from app.services.telegram_client import send_telegram_message

print("1️⃣ Fetching Market Data & News...")
price_data = fetch_current_price("bitcoin")
news_data = fetch_latest_news("bitcoin", limit=3)

if price_data and news_data:
    print("Saving to Supabase...")
    save_market_data(price_data)
    save_news_data(news_data, "bitcoin")
    
    print(" AI is analyzing the market...")
    ai_decision = analyze_market_data(price_data, news_data)
    
    if ai_decision:
        print("Sending Telegram Notification...")
        

        signal_icon = "🟢" if ai_decision['signal'] == "BUY" else "🔴" if ai_decision['signal'] == "SELL" else "⚪"
        

        
        telegram_msg = f"""
<b>AI Crypto Update: {price_data['coin'].upper()}</b>

 <b>Price:</b> ${price_data['price_usd']}
 <b>24h Change:</b> {price_data['change_24h_percent']}%

{signal_icon} <b>Signal:</b> {ai_decision['signal']} (Confidence: {ai_decision['confidence']}%)
 <b>Reason:</b> {ai_decision['reason']}
"""

        response = send_telegram_message(telegram_msg)
        if response:
            print(" Message sent successfully! Check your phone.")
        else:
            print(" Failed to send message. Check the errors above.")