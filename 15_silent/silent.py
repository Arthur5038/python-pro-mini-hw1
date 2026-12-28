# кодеш-портур · 15. Тишина

from functools import wraps


def silent(default):
    def decorate(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            try:
                return func(*args, **kwargs)
            except Exception:
                return default

        return wrapper

    return decorate
