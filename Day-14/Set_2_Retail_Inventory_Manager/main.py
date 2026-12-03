from collections import deque
from dataclasses import dataclass
from functools import total_ordering
from typing import Callable, Final, Generic, TypeVar


LOW_STOCK_LIMIT: Final[int] = 5

T = TypeVar("T")


@total_ordering
class Product:
    def __init__(self, sku, name, category, stock, price):
        self.sku = sku
        self.name = name
        self.category = category
        self.stock = stock
        self.price = price

    def _sort_key(self):
        return (
            self.category.casefold(),
            -self.stock,
            self.name.casefold(),
            self.sku,
        )

    def __eq__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self._sort_key() == other._sort_key()

    def __lt__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self._sort_key() < other._sort_key()

    def __str__(self):
        return (
            f"{self.sku:<7} | {self.name:<18} | "
            f"{self.category:<12} | {self.stock:>5} | "
            f"Rs.{self.price:>8.2f}"
        )

    def __repr__(self):
        return (
            f"Product(sku={self.sku!r}, name={self.name!r}, "
            f"category={self.category!r}, stock={self.stock}, "
            f"price={self.price})"
        )


@dataclass
class Supplier:
    supplier_id: str
    name: str
    contact: str


class Repository(Generic[T]):
    def __init__(self, key_getter: Callable[[T], str]):
        self._items: dict[str, T] = {}
        self._key_getter = key_getter

    def add(self, item: T):
        key = self._key_getter(item)

        if key in self._items:
            raise ValueError(f"Item with key {key} already exists")

        self._items[key] = item

    def get(self, key: str):
        return self._items.get(key)

    def remove(self, key: str):
        return self._items.pop(key, None)

    def get_all(self):
        return list(self._items.values())

    def __len__(self):
        return len(self._items)


class InventoryManager:
    def __init__(self):
        self.inventory: dict[str, Product] = {}
        self.activity_log = deque(maxlen=10)

    def add_product(self, product: Product):
        if product.sku in self.inventory:
            raise ValueError(f"SKU {product.sku} already exists")

        self.inventory[product.sku] = product
        self.activity_log.append(
            f"Added {product.sku}: {product.stock} units"
        )

    def update_stock(self, sku: str, quantity: int):
        if sku not in self.inventory:
            raise KeyError(f"Product {sku} not found")

        product = self.inventory[sku]
        old_stock = product.stock
        product.stock = quantity

        self.activity_log.append(
            f"Updated {sku}: {old_stock} -> {quantity}"
        )

    def remove_product(self, sku: str):
        product = self.inventory.pop(sku, None)

        if product is None:
            return False

        self.activity_log.append(f"Removed {sku}")
        return True

    def get_low_stock(self):
        return [
            product
            for product in self.inventory.values()
            if product.stock <= LOW_STOCK_LIMIT
        ]

    def sort_products(self):
        return sorted(
            self.inventory.values(),
            key=lambda product: (
                product.category.casefold(),
                -product.stock,
                product.name.casefold(),
                product.sku,
            ),
        )


def create_products():
    return [
        Product("P101", "Keyboard", "Electronics", 12, 1200),
        Product("P102", "Mouse", "Electronics", 4, 650),
        Product("P103", "Monitor", "Electronics", 8, 9500),
        Product("P104", "USB Cable", "Accessories", 3, 250),
        Product("P105", "Headphones", "Electronics", 5, 1800),
        Product("P106", "Notebook", "Stationery", 20, 60),
        Product("P107", "Pen Set", "Stationery", 7, 120),
        Product("P108", "Desk Lamp", "Furniture", 2, 900),
    ]


def demonstrate_integer_caching():
    print("\nINTEGER CACHING AND IDENTITY")

    first_small = 100
    second_small = 100

    first_large = int("1000")
    second_large = int("1000")

    print(f"Small integers: {first_small is second_small}")
    print(f"Large integers: {first_large is second_large}")
    print(f"Large integer values equal: {first_large == second_large}")


def main():
    manager = InventoryManager()

    print("STEP 1 - ADD PRODUCTS")
    products = create_products()

    for product in products:
        manager.add_product(product)
        print(f"Added {product.sku} - {product.name}")

    print(f"Total products: {len(manager.inventory)}")

    print("\nSTEP 2 - UPDATE STOCK")
    manager.update_stock("P102", 10)
    print("P102 stock updated to 10")

    print("\nSTEP 3 - REMOVE PRODUCT")
    manager.remove_product("P108")
    print("P108 removed")

    print("\nSTEP 4 - LOW-STOCK PRODUCTS")
    low_stock_products = manager.get_low_stock()

    for product in low_stock_products:
        print(product)

    print("\nSTEP 5 - SORTED INVENTORY")
    for product in manager.sort_products():
        print(product)

    print("\nSTEP 6 - TOTAL_ORDERING DEMONSTRATION")
    product_a = Product("P201", "Keyboard", "Electronics", 12, 1200)
    product_b = Product("P202", "Mouse", "Electronics", 4, 650)

    print(f"product_a < product_b: {product_a < product_b}")
    print(f"product_a > product_b: {product_a > product_b}")
    print(f"product_a == product_b: {product_a == product_b}")

    print("\nSTEP 7 - RECENT ACTIVITY LOG")
    for activity in manager.activity_log:
        print(activity)

    print("\nSTEP 8 - GENERIC REPOSITORY")

    product_repository = Repository[Product](lambda product: product.sku)
    supplier_repository = Repository[Supplier](
        lambda supplier: supplier.supplier_id
    )

    for product in manager.inventory.values():
        product_repository.add(product)

    suppliers = [
        Supplier("S101", "TechSource", "9876543210"),
        Supplier("S102", "OfficeMart", "9876501234"),
    ]

    for supplier in suppliers:
        supplier_repository.add(supplier)

    print(f"Products in repository: {len(product_repository)}")
    print(f"Suppliers in repository: {len(supplier_repository)}")

    print("Product lookup:", product_repository.get("P101"))
    print("Supplier lookup:", supplier_repository.get("S101"))

    print("\nSTEP 9 - INTEGER CACHING")
    demonstrate_integer_caching()


if __name__ == "__main__":
    main()