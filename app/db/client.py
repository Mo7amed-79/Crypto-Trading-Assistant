from app.services.supabase_client import SupabaseClient

_db = None

def get_db():
    global _db
    if _db is None:
        _db = SupabaseClient()
    return _db
