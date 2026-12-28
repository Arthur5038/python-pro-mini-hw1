# кодеш-портур · 10. Шаббат

from functools import wraps


def shabbat(func):
    stopped = False

    @wraps(func)
    def wrapper(*args, **kwargs):
        nonlocal stopped
        if stopped:
            return "Отдых"
        result = func(*args, **kwargs)
        if isinstance(result, str) and len(result) == 6:
            stopped = True
            return "Отдых"
        return result

    return wrapper
