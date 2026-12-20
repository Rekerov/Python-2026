from abc import ABC, abstractmethod


class GeometricFigure(ABC):
    @classmethod
    def name(cls):
        return cls.title

    @abstractmethod
    def area(self):
        pass

    def __repr__(self):
        return "{} ({}), цвет: {}, площадь: {:.2f}".format(
            self.name(), self.size, self.color.value, self.area())
