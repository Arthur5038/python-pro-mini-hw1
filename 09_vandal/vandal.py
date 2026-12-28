# кодеш-портур · 9. Вредитель

from functools import wraps


def vandal(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)

    if wrapper.__doc__ is not None:
        wrapper.__doc__ = wrapper.__doc__[::-1]
    return wrapper
