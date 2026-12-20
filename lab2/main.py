import sys
import colorama
from lab_python_oop.rectangle import Rectangle
from lab_python_oop.square import Square
from lab_python_oop.circle import Circle


if __name__ == "__main__":
    colorama.init(autoreset=True)
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    if n < 1:
        sys.exit("Нужен положительный номер")
    for figure in (Rectangle(n, n, "синий"), Circle(n, "зелёный"), Square(n)):
        print(colorama.Style.BRIGHT + repr(figure))
