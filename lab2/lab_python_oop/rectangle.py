from .geometric_figure import GeometricFigure
from .figure_color import FigureColor


class Rectangle(GeometricFigure):
    title = "Прямоугольник"

    def __init__(self, width, height, color):
        self.width, self.height = width, height
        self.color = FigureColor(color)
        self.size = f"{width} x {height}"

    def area(self):
        return self.width * self.height

