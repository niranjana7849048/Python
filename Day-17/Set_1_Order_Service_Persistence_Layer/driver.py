
import pyodbc

from main import OrderDAO, get_connection


def test_connection():

    with get_connection() as connection:
        cursor = connection.cursor()

        try:
            cursor.execute("SELECT 1")

            assert cursor.fetchone()[0] == 1

        finally:
            cursor.close()

    print("Connection test passed")


def test_create_and_get():

    dao = OrderDAO()

    order_id = dao.create(
        "Driver Test Customer",
        1,
        1,
        55000
    )

    order = dao.get_by_id(order_id)

    assert order is not None
    assert order["CustomerName"] == "Driver Test Customer"
    assert order["Quantity"] == 1

    dao.delete(order_id)

    print("Create and get tests passed")


def test_update_and_delete():

    dao = OrderDAO()

    order_id = dao.create(
        "Update Test Customer",
        2,
        1,
        1500
    )

    assert dao.update_status(order_id, "SHIPPED")

    order = dao.get_by_id(order_id)

    assert order["OrderStatus"] == "SHIPPED"

    assert dao.delete(order_id)
    assert dao.get_by_id(order_id) is None

    print("Update and delete tests passed")


def test_stored_procedure():

    dao = OrderDAO()

    result = dao.place_order(
        "Procedure Test Customer",
        2,
        1
    )

    assert result["order_id"] > 0
    assert result["total_amount"] == 1500

    print("Stored procedure test passed")


def test_rollback():

    dao = OrderDAO()

    product_id = 3
    stock_before = dao.get_product_stock(product_id)

    try:
        dao.place_order(
            "Rollback Test",
            product_id,
            stock_before + 100
        )

    except pyodbc.Error:
        pass

    else:
        raise AssertionError(
            "Insufficient stock was not rejected."
        )

    stock_after = dao.get_product_stock(product_id)

    assert stock_before == stock_after

    print("Rollback test passed")


def test_list():

    dao = OrderDAO()

    orders = dao.list()

    assert isinstance(orders, list)

    print("List test passed")


def run_tests():

    print("RUNNING ORDER SERVICE TESTS\n")

    test_connection()
    test_create_and_get()
    test_update_and_delete()
    test_stored_procedure()
    test_rollback()
    test_list()

    print("\nAll tests passed")


if __name__ == "__main__":
    run_tests()
