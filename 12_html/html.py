# кодеш-портур · 12. HTML

from functools import wraps


def html(tag):
    def decorate(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            return f"<{tag}>{func(*args, **kwargs)}</{tag}>"

        return wrapper

    return decorate
