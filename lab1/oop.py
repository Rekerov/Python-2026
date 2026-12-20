# Уравнение хранит коэффициенты и вычисляет корни методом roots.
from dataclasses import dataclass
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


@dataclass
class Equation:
    a: float
    b: float
    c: float

    def roots(self):
        if not self.a and not self.b:
            return None if not self.c else []
        if not self.a:
            values = [-self.c/self.b]
        else:
            d = self.b**2 - 4*self.a*self.c
            if d < 0:
                return []
            values = [(-self.b + sign*sqrt(d))/(2*self.a)
                      for sign in (1, -1)]
        return sorted({sign*sqrt(abs(t)) for t in values
                       if t >= 0 for sign in (1, -1)})


if __name__ == "__main__":
    run(lambda a, b, c: Equation(a, b, c).roots())
