# кодеш-портур · 4. Польская запись

def polish(expr):
    if isinstance(expr, int):
        return str(expr)
    operator, left, right = expr
    return f"{operator} {polish(left)} {polish(right)}"
