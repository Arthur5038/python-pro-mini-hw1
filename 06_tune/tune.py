# кодеш-портур · 6. Одна частота

FREQ = 100


def listen():
    return FREQ


def tune(delta):
    global FREQ
    FREQ += delta
    return FREQ
