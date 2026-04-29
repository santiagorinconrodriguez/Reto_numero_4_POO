## Reto n° 4
### Nombre: Brayan Santiago Rincón Rodríguez
### Curso: Programación Orientada a Objetos

- Include the class exercise in the repo.

``` python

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

``` 

- The restaurant revisted

Add setters and getters to all subclasses for menu item

Override calculate_total_price() according to the order composition (e.g if the order includes a main course apply some disccount on beverages)

Add the class Payment() following the class example.

```python

"""
Este código implementa los siguientes conceptos vistos en POO:

Podemos observar que MenuItem es la clase base, luego Beverage, Appetizer,
MainCourse y Dessert heredan de MenuItem. Como también Payment es clase base de Cash y Card.

Todos los atributos son privados y Se accede mediante getters y setters en todas las clases.
También observamos que el método message() se redefine en cada subclase de MenuItem y también
el método pay() se redefine en Cash y Card. La composición la vemos en la clase Order, la cual
contiene múltiples objetos MenuItem dentro de una lista.

"""

from abc import ABC

class MenuItem(ABC):
    def __init__(self, name: str, price: int, category: str):
        self._name = name
        self._price = price
        self._category = category

    def get_name(self):
        return self._name

    def get_price(self):
        return self._price

    def get_category(self):
        return self._category

    def set_name(self, name):
        self._name = name

    def set_price(self, price):
        self._price = price

    def set_category(self, category):
        self._category = category

    def message(self):
        pass


class Beverage(MenuItem):
    def __init__(self, name, price, has_sugar):
        super().__init__(name, price, "beverage")
        self._has_sugar = has_sugar

    def get_has_sugar(self):
        return self._has_sugar

    def set_has_sugar(self, value):
        self._has_sugar = value

    def message(self):
        if self.get_has_sugar() == "Yes":
            return "Sweet drink"
        else:
            return "Sugar-free drink"


class Appetizer(MenuItem):
    def __init__(self, name, price, is_sweet):
        super().__init__(name, price, "appetizer")
        self._is_sweet = is_sweet

    def get_is_sweet(self):
        return self._is_sweet

    def set_is_sweet(self, value):
        self._is_sweet = value

    def message(self):
        if self.get_is_sweet() == "Yes":
            return "Sweet appetizer"
        else:
            return "Not sweet appetizer"


class MainCourse(MenuItem):
    def __init__(self, name, price, is_heavy):
        super().__init__(name, price, "main")
        self._is_heavy = is_heavy

    def get_is_heavy(self):
        return self._is_heavy

    def set_is_heavy(self, value):
        self._is_heavy = value

    def message(self):
        if self.get_is_heavy() == "Yes":
            return "Heavy dish"
        else:
            return "Light dish"


class Dessert(MenuItem):
    def __init__(self, name, price, is_cold):
        super().__init__(name, price, "dessert")
        self._is_cold = is_cold

    def get_is_cold(self):
        return self._is_cold

    def set_is_cold(self, value):
        self._is_cold = value

    def message(self):
        if self.get_is_cold() == "Yes":
            return "Cold dessert"
        else:
            return "Warm dessert"


class Order:
    def __init__(self):
        self._items = []

    def get_items(self):
        return self._items

    def set_items(self, items):
        self._items = items

    def add_item(self, item: MenuItem):
        self._items.append(item)

    def show_items(self):
        for i, item in enumerate(self._items, 1):
            print(i, "-", item.get_name(), "-", item.get_price(), "-", item.message())

    def calculate_total_price(self):
        total = 0
        has_main = False
        has_dessert = False

        for item in self._items:
            if item.get_category() == "main":
                has_main = True
            if item.get_category() == "dessert":
                has_dessert = True

        for item in self._items:
            price = item.get_price()

            if has_main:
                if item.get_category() == "beverage":
                    price = price * 0.90

            total = total + price

        if has_dessert:
            total = total * 0.95

        return total


class Payment(ABC):
    def __init__(self, amount):
        self._amount = amount

    def get_amount(self):
        return self._amount

    def set_amount(self, value):
        self._amount = value

    def pay(self):
        raise NotImplementedError("Subclasses must implement pay()")


class Cash(Payment):
    def pay(self):
        print(f"Paid {self.get_amount()} in cash.")


class Card(Payment):
    def pay(self):
        print(f"Paid {self.get_amount()} with card.")


if __name__ == "__main__":

    order = Order()

    order.add_item(Beverage("Coca-Cola", 4000, "Yes"))
    order.add_item(MainCourse("Bandeja paisa", 30000, "Yes"))
    order.add_item(Dessert("Tres leches", 9000, "No"))

    print("Order items:")
    order.show_items()

    total = order.calculate_total_price()
    print("\nTotal:", total)

    payment = Card(total)
    payment.pay()

```