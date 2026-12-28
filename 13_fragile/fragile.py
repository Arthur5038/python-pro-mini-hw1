# кодеш-портур · 13. Хрупкая функция

from functools import wraps


def fragile(n):
    def decorate(func):
        remaining = n

        @wraps(func)
        def wrapper(*args, **kwargs):
            nonlocal remaining
            if remaining <= 0:
                return "Функция сломана"
            try:
                return func(*args, **kwargs)
            except (ValueError, TypeError, RuntimeError):
                remaining -= 1
                raise

        return wrapper

    return decorate
