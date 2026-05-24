import time
from functools import wraps

def retry(times=3, delay=1):
    def deco(f):
        @wraps(f)
        def wrapper(*a, **kw):
            last = None
            for _ in range(times):
                try:
                    return f(*a, **kw)
                except Exception as e:
                    last = e
                    time.sleep(delay)
            raise last
        return wrapper
    return deco
