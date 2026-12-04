
import os
import pyodbc

from contextlib import contextmanager
from concurrent.futures import ThreadPoolExecutor, as_completed


CONNECTION_STRING = os.getenv("SQLSERVER_CONNECTION_STRING")


@contextmanager
def get_connection():

    if not CONNECTION_STRING:
        raise RuntimeError(
            "SQLSERVER_CONNECTION_STRING is not configured."
        )

    connection = pyodbc.connect(
        CONNECTION_STRING,
        timeout=5,
        autocommit=False
    )

    try:
        yield connection
        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


class OrderDAO:

    def create(
        self,
        customer_name,
        product_id,
        quantity,
        total_amount
    ):

        with get_connection() as connection:
            cursor = connection.cursor()

            try:
                cursor.execute(
                    """
                    INSERT INTO dbo.Orders
                        (CustomerName, ProductID, Quantity, TotalAmount)
                    OUTPUT INSERTED.OrderID
                    VALUES (?, ?, ?, ?)
                    """,
                    customer_name,
                    product_id,
                    quantity,
                    total_amount
                )

                return cursor.fetchone()[0]

            finally:
                cursor.close()

    def get_by_id(self, order_id):

        with get_connection() as connection:
            cursor = connection.cursor()

            try:
                cursor.execute(
                    """
                    SELECT *
                    FROM dbo.Orders
                    WHERE OrderID = ?
                    """,
                    order_id
                )

                row = cursor.fetchone()

                if row is None:
                    return None

                columns = [
                    column[0]
                    for column in cursor.description
                ]

                return dict(zip(columns, row))

            finally:
                cursor.close()

    def update_status(self, order_id, status):

        with get_connection() as connection:
            cursor = connection.cursor()

            try:
                cursor.execute(
                    """
                    UPDATE dbo.Orders
                    SET OrderStatus = ?
                    WHERE OrderID = ?
                    """,
                    status,
                    order_id
                )

                return cursor.rowcount > 0

            finally:
                cursor.close()

    def delete(self, order_id):

        with get_connection() as connection:
            cursor = connection.cursor()

            try:
                cursor.execute(
                    """
                    DELETE FROM dbo.Orders
                    WHERE OrderID = ?
                    """,
                    order_id
                )

                return cursor.rowcount > 0

            finally:
                cursor.close()

    def list(self):

        with get_connection() as connection:
            cursor = connection.cursor()

            try:
                cursor.execute(
                    """
                    SELECT *
                    FROM dbo.Orders
                    ORDER BY OrderID
                    """
                )

                columns = [
                    column[0]
                    for column in cursor.description
                ]

                return [
                    dict(zip(columns, row))
                    for row in cursor.fetchall()
                ]

            finally:
                cursor.close()

    def place_order(self, customer_name, product_id, quantity):

        with get_connection() as connection:
            cursor = connection.cursor()

            try:
                cursor.execute(
                    "{CALL dbo.usp_PlaceOrder (?, ?, ?)}",
                    customer_name,
                    product_id,
                    quantity
                )

                row = cursor.fetchone()

                if row is None:
                    raise RuntimeError(
                        "Stored procedure returned no result."
                    )

                return {
                    "order_id": row[0],
                    "total_amount": float(row[1])
                }

            finally:
                cursor.close()

    def get_product_stock(self, product_id):

        with get_connection() as connection:
            cursor = connection.cursor()

            try:
                cursor.execute(
                    """
                    SELECT StockQuantity
                    FROM dbo.Products
                    WHERE ProductID = ?
                    """,
                    product_id
                )

                row = cursor.fetchone()

                return row[0] if row else None

            finally:
                cursor.close()


def demonstrate_crud():

    print("\nORDER DAO CRUD")

    dao = OrderDAO()

    order_id = dao.create(
        "CRUD Test Customer",
        1,
        1,
        55000
    )

    print("Created order:", order_id)

    order = dao.get_by_id(order_id)
    print("Fetched customer:", order["CustomerName"])

    updated = dao.update_status(order_id, "SHIPPED")
    print("Updated:", updated)

    order = dao.get_by_id(order_id)
    print("Updated status:", order["OrderStatus"])

    deleted = dao.delete(order_id)
    print("Deleted:", deleted)


def demonstrate_rollback():

    print("\nTRANSACTION ROLLBACK")

    dao = OrderDAO()

    product_id = 3
    stock_before = dao.get_product_stock(product_id)

    print("Stock before:", stock_before)

    try:
        dao.place_order(
            "Rollback Test",
            product_id,
            stock_before + 100
        )

    except pyodbc.Error:
        print("Order rejected: Insufficient stock.")

    stock_after = dao.get_product_stock(product_id)

    print("Stock after:", stock_after)
    print("Stock unchanged:", stock_before == stock_after)


def demonstrate_sql_injection():

    print("\nSQL INJECTION DEMONSTRATION")

    dao = OrderDAO()

    # Create test records for the demonstration.
    dao.create("Alice", 1, 1, 55000)
    dao.create("Bob", 2, 1, 1500)

    payload = "' OR 1=1 --"

    with get_connection() as connection:
        cursor = connection.cursor()

        try:
            # Vulnerable string-formatted query.
            unsafe_query = f"""
                SELECT OrderID, CustomerName
                FROM dbo.Orders
                WHERE CustomerName = '{payload}'
            """

            cursor.execute(unsafe_query)
            unsafe_rows = cursor.fetchall()

            print(
                "Unsafe query returned:",
                len(unsafe_rows),
                "rows"
            )

            # Safe parameterized query.
            safe_query = """
                SELECT OrderID, CustomerName
                FROM dbo.Orders
                WHERE CustomerName = ?
            """

            cursor.execute(safe_query, payload)
            safe_rows = cursor.fetchall()

            print(
                "Parameterized query returned:",
                len(safe_rows),
                "rows"
            )

        finally:
            cursor.close()


def demonstrate_view_fetch():

    print("\nVIEW FETCH METHODS")

    with get_connection() as connection:
        cursor = connection.cursor()

        try:
            query = """
                SELECT *
                FROM dbo.vw_order_summary
                ORDER BY OrderID
            """

            cursor.execute(query)
            print("fetchone():", cursor.fetchone())

            cursor.execute(query)
            print("fetchmany(3):", cursor.fetchmany(3))

            cursor.execute(query)
            rows = cursor.fetchall()

            print("fetchall() count:", len(rows))

        finally:
            cursor.close()


def place_concurrent_order(index):

    # Each task creates its own DAO operation.
    # Each operation opens and closes its own connection.
    dao = OrderDAO()

    result = dao.place_order(
        f"ConcurrentCustomer{index}",
        2,
        1
    )

    return result["order_id"]


def demonstrate_concurrency():

    print("\nCONCURRENT ORDER PROCESSING")

    order_ids = []

    with ThreadPoolExecutor(max_workers=5) as executor:

        futures = [
            executor.submit(place_concurrent_order, index)
            for index in range(1, 21)
        ]

        for future in as_completed(futures):
            order_ids.append(future.result())

    print("Orders submitted: 20")
    print("Orders completed:", len(order_ids))
    print("Unique order IDs:", len(set(order_ids)))


def main():

    demonstrate_crud()
    demonstrate_rollback()
    demonstrate_sql_injection()
    demonstrate_view_fetch()
    demonstrate_concurrency()


if __name__ == "__main__":
    main()
