from dataclasses import dataclass
from math import sqrt
from common import run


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
