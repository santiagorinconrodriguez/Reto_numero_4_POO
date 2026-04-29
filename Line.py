"""
El siguiente programa implementa los nuevos conceptos aprendidos de POO:

Podemos observar que Shape es la superclase, además, 
Rectangle hereda de Shape y Square hereda de Rectangle.

Los métodos compute_area() y compute_perimeter() están definidos en Shape
y son redefinidos en las clases Rectangle y Square. Los atributos están 
protegidos con "_" como lo son: _width, _height, _center; a los cuales
Se accede mediante getters y setters.

Vemos la composición con la clase Shape que contiene un objeto Point como centro.
y la clase Line está compuesta por dos objetos Point (inicio y fin).
Por último la clase Shape actúa como clase base abstracta usando ABC.
La cual, define métodos que deben ser implementados por las clases hijas.
"""


import math
from abc import ABC


class Point:
    def __init__(self, x: float, y: float):
        self._x = x
        self._y = y

    def get_x(self):
        return self._x

    def get_y(self):
        return self._y

    def set_x(self, value):
        self._x = value

    def set_y(self, value):
        self._y = value


class Line:
    def __init__(self, start: Point, end: Point):
        self._start = start
        self._end = end

    def get_start(self):
        return self._start

    def get_end(self):
        return self._end

    def set_start(self, p: Point):
        self._start = p

    def set_end(self, p: Point):
        self._end = p

    def compute_length(self):
        return math.sqrt(
            (self.get_end().get_x() - self.get_start().get_x()) ** 2 +
            (self.get_end().get_y() - self.get_start().get_y()) ** 2
        )


class Shape(ABC):

    def __init__(self, center: Point):
        self._center = center

    def get_center(self):
        return self._center

    def set_center(self, p: Point):
        self._center = p

    def compute_area(self):
        pass

    def compute_perimeter(self):
        pass


class Rectangle(Shape):

    def __init__(self, width: float, height: float, center: Point):
        super().__init__(center)
        self._width = width
        self._height = height

    def get_width(self):
        return self._width

    def get_height(self):
        return self._height

    def set_width(self, value):
        self._width = value

    def set_height(self, value):
        self._height = value

    def compute_area(self):
        return self.get_width() * self.get_height()

    def compute_perimeter(self):
        return 2 * (self.get_width() + self.get_height())

    def is_point_inside(self, point: Point):
        half_w = self.get_width() / 2
        half_h = self.get_height() / 2

        cx = self.get_center().get_x()
        cy = self.get_center().get_y()

        return (
            cx - half_w <= point.get_x() <= cx + half_w and
            cy - half_h <= point.get_y() <= cy + half_h
        )


class Square(Rectangle):

    def __init__(self, side: float, center: Point):
        super().__init__(side, side, center)

    def get_side(self):
        return self.get_width()

    def set_side(self, value):
        self.set_width(value)
        self.set_height(value)

    def compute_area(self):
        return self.get_width() ** 2

    def compute_perimeter(self):
        return 4 * self.get_width()


if __name__ == "__main__":

    center = Point(2, 1)

    rect = Rectangle(width=4, height=2, center=center)
    square = Square(side=4, center=Point(0, 0))

    print("Área rectángulo:", rect.compute_area())
    print("Perímetro rectángulo:", rect.compute_perimeter())

    print("Área cuadrado:", square.compute_area())
    print("Perímetro cuadrado:", square.compute_perimeter())

    p = Point(2, 1)
    print("¿Punto dentro del rectángulo?:", rect.is_point_inside(p))