def format_number(n):
    if n < 10_000:
        return f"{n:,}"

    for size, suffix in ((10**12, "T"), (10**9, "B"), (10**6, "M"), (10**3, "K")):
        if n >= size:
            whole = n // size
            decimals = 2 if whole < 10 else 1 if whole < 100 else 0
            scaled = n * 10**decimals // size  # round down
            return f"{scaled / 10**decimals:.{decimals}f}{suffix}"
