from supabase import create_client, Client
from config.config import SUPABASE_URL, SUPABASE_KEY

def get_supabase_client() -> Client:
    """
    دالة لإنشاء اتصال بقاعدة بيانات Supabase
    """
    if not SUPABASE_URL or not SUPABASE_KEY:
        raise ValueError("⚠️ Supabase credentials are missing in .env file!")
    
    return create_client(SUPABASE_URL, SUPABASE_KEY)