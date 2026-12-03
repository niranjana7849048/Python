
from main import (
    InventoryManager,
    Product,
    Repository,
    Supplier,
    create_products,
)


def run_tests():
    manager = InventoryManager()

    for product in create_products():
        manager.add_product(product)

    assert len(manager.inventory) == 8

    manager.update_stock("P102", 10)
    assert manager.inventory["P102"].stock == 10

    assert manager.remove_product("P108") is True
    assert manager.remove_product("P999") is False
    assert len(manager.inventory) == 7

    low_stock = manager.get_low_stock()
    assert {product.sku for product in low_stock} == {"P104", "P105"}

    sorted_products = manager.sort_products()
    assert sorted_products[0].category == "Accessories"
    assert sorted_products[-1].category == "Stationery"

    product_a = Product("P201", "Keyboard", "Electronics", 12, 1200)
    product_b = Product("P202", "Mouse", "Electronics", 4, 650)

    assert product_a < product_b
    assert product_b > product_a
    assert product_a <= product_b is False

    product_repository = Repository[Product](lambda product: product.sku)
    product_repository.add(product_a)
    assert product_repository.get("P201") is product_a
    assert len(product_repository) == 1

    supplier_repository = Repository[Supplier](
        lambda supplier: supplier.supplier_id
    )
    supplier = Supplier("S101", "TechSource", "9876543210")
    supplier_repository.add(supplier)

    assert supplier_repository.get("S101") is supplier
    assert len(supplier_repository) == 1

    assert len(manager.activity_log) == 10

    print("All Set 2 tests passed.")
    print("Initial products: 8")
    print("Products after removal: 7")
    print("Low-stock products: 2")
    print("Recent activity entries: 10")
    print("Product repository: 1 item")
    print("Supplier repository: 1 item")


if __name__ == "__main__":
    run_tests()
