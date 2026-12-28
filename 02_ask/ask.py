# кодеш-портур · 2. Не передали

_MISSING = object()


def ask(answer=_MISSING):
    if answer is _MISSING:
        return "не передали"
    return answer
