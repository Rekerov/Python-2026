# Восстанавливаем действительные корни по знаку t = x².
from math import sqrt
# Повторяем ввод только для ошибочного или отсутствующего коэффициента.
import math
import sys


def read(index, name):
    value = sys.argv[index] if index < len(sys.argv) else None
    while True:
        try:
            number = float(value)
            if math.isfinite(number):
                return number
        except (ValueError, TypeError):
            pass
        value = input(f"Введите конечное число {name}: ")


def run(solve):
    a, b, c = (read(i, name) for i, name in enumerate("ABC", 1))
    if a:
        print("D =", b*b - 4*a*c)
    roots = solve(a, b, c)
    if roots is None:
        print("Подходит любое действительное число")
    elif roots:
        print("Корни:", *roots)
    else:
        print("Действительных корней нет")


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
