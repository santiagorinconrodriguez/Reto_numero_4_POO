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