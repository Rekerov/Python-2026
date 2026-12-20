from math import sqrt
from common import run


def invert(t):
    match t:
        case 0:
            return [0.0]
        case _ if t > 0:
            return [-sqrt(t), sqrt(t)]
        case _:
            return []


def solve(a, b, c):
    match a, b, c, b*b - 4*a*c:
        case 0, 0, 0, _:
            return None
        case 0, 0, _, _:
            return []
        case 0, _, _, _:
            return invert(-c/b)
        case _, _, _, d if d < 0:
            return []
        case _, _, _, d:
            values = map(lambda s: (-b+s*sqrt(d))/(2*a), (1, -1))
            return sorted(set().union(*map(invert, values)))


if __name__ == "__main__":
    run(solve)
