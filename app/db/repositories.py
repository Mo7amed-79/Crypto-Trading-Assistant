from app.services.supabase_client import get_supabase_client

# بنفتح الاتصال مرة واحدة هنا
supabase = get_supabase_client()

def save_market_data(data: dict):
    """
    حفظ بيانات السعر في جدول market_data
    """
    try:
        response = supabase.table("market_data").insert(data).execute()
        return response.data
    except Exception as e:
        print(f"Error saving market data: {e}")
        return None

def save_news_data(news_list: list, coin: str):
    """
    حفظ الأخبار في جدول news_history
    """
    try:
        # بنجهز الداتا عشان تتوافق مع أعمدة الجدول
        records = [{"coin": coin, "title": item['title'], "source": item['source']} for item in news_list]
        response = supabase.table("news_history").insert(records).execute()
        return response.data
    except Exception as e:
        print(f"Error saving news data: {e}")
        return None