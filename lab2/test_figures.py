import unittest
from math import pi
from main import Rectangle, Square, Circle


class Areas(unittest.TestCase):
    def test_shapes(self):
        self.assertEqual(Rectangle(3, 5, "синий").area(), 15)
        self.assertEqual(Square(4).area(), 16)
        self.assertAlmostEqual(Circle(2, "зелёный").area(), 4*pi)


if __name__ == "__main__":
    unittest.main()
