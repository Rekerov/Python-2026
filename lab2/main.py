import sys
import unittest
from math import pi
from rich.console import Console
from lab_python_oop.rectangle import Rectangle
from lab_python_oop.square import Square
from lab_python_oop.circle import Circle


def main():
    # Номер в списке можно уточнить при запуске без правки исходников.
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    if n < 1:
        sys.exit("Нужен положительный номер")
    console = Console()
    figures = [Rectangle(n, n, "синий"), Circle(n, "зелёный"), Square(n)]
    for figure, style in zip(figures, ("blue", "green", "red")):
        console.print(repr(figure), style=style, highlight=False)




class Areas(unittest.TestCase):
    def test_shapes(self):
        self.assertEqual(Rectangle(3, 5, "синий").area(), 15)
        self.assertEqual(Square(4).area(), 16)
        self.assertAlmostEqual(Circle(2, "зелёный").area(), 4*pi)


if __name__ == "__main__":
    if "--test" in sys.argv:
        unittest.main(argv=[sys.argv[0]])
    else:
        main()
