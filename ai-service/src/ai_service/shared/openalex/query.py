def any_of(terms: list[str]) -> str:
    quoted = [f'"{term}"' for term in terms]
    return "(" + " OR ".join(quoted) + ")"

def both_of(first: list[str], last: list[str]) -> str:
    return f"{any_of(first)} AND {any_of(last)}"