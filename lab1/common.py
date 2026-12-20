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
