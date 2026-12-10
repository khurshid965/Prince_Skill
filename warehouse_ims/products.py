from abc import ABC, abstractmethod
import os


# Location Class
class Location:
    def __init__(self, aisle, shelf):
        self.aisle = aisle
        self.shelf = shelf

    def get_code(self):
        return f"Zone-{self.aisle}-Rack{self.shelf}"


# Abstract Base Class
class BaseProduct(ABC):
    def __init__(self, sku, name, price):
        self.sku = sku
        self.name = name
        self.price = max(0.0, float(price))

    @abstractmethod
    def calculate_tax(self):
        pass


# StockItem Class
class StockItem(BaseProduct):
    def __init__(self, sku, name, price, qty, aisle, shelf):
        super().__init__(sku, name, price)

        if not isinstance(qty, (int, float)) or isinstance(qty, bool):
            raise ValueError("Quantity must be a number")

        self._qty = max(0, qty)
        self.location = Location(aisle, shelf)

    @property
    def quantity(self):
        return self._qty

    def calculate_tax(self):
        return self.price * 0.18

    def restock(self, amount):
        if not isinstance(amount, (int, float)) or isinstance(amount, bool):
            raise ValueError("Amount must be a number")

        if amount <= 0:
            raise ValueError("Restock amount must be positive")

        self._qty += amount


# Secure API Key
API_KEY = os.getenv("WAREHOUSE_API_KEY")


if __name__ == "__main__":

    p = StockItem(
        "SKU-99",
        "Router",
        4500.0,
        10,
        "A",
        "4"
    )

    print("Product:", p.name)
    print("SKU:", p.sku)
    print("Quantity:", p.quantity)
    print("Location:", p.location.get_code())
    print("Tax: Rs.", p.calculate_tax())

    print("API Key Loaded:", bool(API_KEY))