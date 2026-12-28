# кодеш-портур · 8. Пресет

def partial(func, /, *args, **kwargs):
    def preset(*new_args, **new_kwargs):
        return func(*args, *new_args, **(kwargs | new_kwargs))

    return preset
