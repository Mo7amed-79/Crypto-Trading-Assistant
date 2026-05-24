import json
from openai import OpenAI
from config.config import OPENAI_API_KEY

def analyze_market_data(price_data: dict, news_data: list) -> dict:
    """
    إرسال بيانات السوق والأخبار لـ OpenAI لتحليلها واستخراج قرار التداول
    """
    if not OPENAI_API_KEY:
        print("⚠️ OpenAI API Key is missing!")
        return None

    client = OpenAI(api_key=OPENAI_API_KEY)
    
    # تجميع الأخبار في نص واحد عشان الموديل يقراها
    news_text = "\n".join([f"- {item['title']} (Source: {item['source']})" for item in news_data])
    
    # الـ Prompt اللي بيشكل عقل المحلل المالي
    prompt = f"""
    You are an expert AI Crypto Trading Assistant.
    Analyze the current market data and latest news to provide a trading signal for {price_data['coin']}.

    Current Market Data:
    - Price: ${price_data['price_usd']}
    - 24h Change: {price_data['change_24h_percent']}%

    Latest News:
    {news_text}

    Based on this information, decide whether the user should BUY, SELL, or HOLD.
    Respond STRICTLY in JSON format with the following keys:
    - "signal": either "BUY", "SELL", or "HOLD".
    - "confidence": a number between 0 and 100 indicating your confidence in the signal.
    - "reason": a short, concise 1-2 sentence explanation of why you made this decision based on the provided news and price trend.
    """

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini", # استخدمنا الموديل ده لأنه سريع جداً ورخيص وممتاز في المهام دي
            messages=[
                {"role": "system", "content": "You are a professional financial analyst AI."},
                {"role": "user", "content": prompt}
            ],
            response_format={ "type": "json_object" } # بنجبره يرد بـ JSON
        )
        
        # تحويل رد الموديل لـ Dictionary في بايثون
        result = json.loads(response.choices[0].message.content)
        return result
        
    except Exception as e:
        print(f"OpenAI Error: {e}")
        return None