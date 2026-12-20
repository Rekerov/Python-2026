from math import sqrt
from common import run


def solve(a, b, c):
    if a == b == 0:
        return None if c == 0 else []
    if a == 0:
        values = [-c/b]
    else:
        d = b*b - 4*a*c
        if d < 0:
            return []
        values = [(-b + sqrt(d))/(2*a), (-b - sqrt(d))/(2*a)]
    roots = set()
    for t in values:
        if t >= 0:
            roots.update([sqrt(abs(t)), -sqrt(abs(t))])
    return sorted(roots)


if __name__ == "__main__":
    run(solve)
