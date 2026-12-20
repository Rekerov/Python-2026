from .rectangle import Rectangle


class Square(Rectangle):
    title = "Квадрат"

    def __init__(self, side, color="красный"):
        super().__init__(side, side, color)
        self.size = f"сторона {side}"
