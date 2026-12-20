from math import pi
from .geometric_figure import GeometricFigure
from .figure_color import FigureColor


class Circle(GeometricFigure):
    title = "Круг"

    def __init__(self, radius, color):
        self.radius = radius
        self.color = FigureColor(color)
        self.size = f"радиус {radius}"

    def area(self):
        return pi * self.radius**2
