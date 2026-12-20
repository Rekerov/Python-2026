# Сначала решаем уравнение для t = x², затем восстанавливаем x.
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
