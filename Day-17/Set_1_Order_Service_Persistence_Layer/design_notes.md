
# Design Notes – Order Service Persistence Layer

## 1. Business Requirement

The order service must support:

- Creating orders.
- Retrieving orders by ID.
- Updating order status.
- Deleting orders.
- Listing orders.
- Placing orders through a stored procedure.
- Preventing SQL injection.
- Handling insufficient stock using transaction rollback.
- Processing concurrent orders.

## 2. OrderDAO

OrderDAO separates database operations from business logic.

| Method | Responsibility |
|---|---|
| create() | Inserts a new order |
| get_by_id() | Retrieves an order by ID |
| update_status() | Changes order status |
| delete() | Deletes an order |
| list() | Retrieves all orders |
| place_order() | Calls the stored procedure |

Parameterized queries are used for CRUD operations.

## 3. Parameterized Queries

Parameterized queries separate SQL commands from user input.

Example:

    cursor.execute(
        "SELECT * FROM dbo.Orders WHERE OrderID = ?",
        order_id
    )

The question mark is a parameter placeholder.

The database driver passes the value separately rather than treating it as SQL syntax.

## 4. SQL Injection

Unsafe query:

    query = f"""
        SELECT *
        FROM dbo.Orders
        WHERE CustomerName = '{customer_name}'
    """

A malicious input such as:

    ' OR 1=1 --

can modify the query condition and return unintended records.

Safe query:

    cursor.execute(
        "SELECT * FROM dbo.Orders WHERE CustomerName = ?",
        customer_name
    )

The parameterized query treats the input as a value.

The demonstration uses SELECT statements and does not execute destructive SQL commands.

## 5. Stored Procedure

The usp_PlaceOrder procedure:

1. Begins a transaction.
2. Checks product availability.
3. Locks the product row during the stock check.
4. Deducts the required stock.
5. Inserts the order.
6. Commits the transaction.

If stock is insufficient, SQL Server raises an error and rolls back the transaction.

The Python application catches the database error.

## 6. Transaction Rollback

Example:

| Description | Quantity |
|---|---:|
| Initial stock | 300 |
| Requested quantity | 400 |
| Order result | Rejected |
| Final stock | 300 |

The order is not inserted and the stock remains unchanged.

This prevents partial updates.

## 7. Context Manager

The get_connection() context manager manages database connections.

It:

- Opens the connection.
- Commits successful operations.
- Rolls back failed operations.
- Closes the connection.

This prevents connection leaks and ensures transaction cleanup.

## 8. View and Fetch Methods

The application reads records from vw_order_summary.

| Method | Description | Memory effect |
|---|---|---|
| fetchone() | Retrieves one row | Low memory use |
| fetchmany() | Retrieves a specified number of rows | Controls batch size |
| fetchall() | Retrieves all remaining rows | Can consume substantial memory |

For large datasets, fetchmany() is generally preferable because it allows records to be processed in batches.

## 9. Concurrent Order Processing

ThreadPoolExecutor submits 20 independent order requests.

The example uses five worker threads.

Each order operation obtains its own database connection.

A database connection contains transaction state and cursors. Sharing one connection across simultaneous operations can cause conflicts and incorrect transaction handling.

Therefore, each worker uses an independent connection.

## 10. Threading and the GIL

Database operations are I/O-bound.

While one thread waits for the database response, another thread can execute a separate request.

ThreadPoolExecutor helps overlap these waiting periods.

The Python Global Interpreter Lock does not prevent I/O-bound concurrency in this example.

## 11. CRUD Versus Actual Order Placement

The create() method performs a direct database insert for CRUD demonstration.

It does not deduct inventory.

The place_order() method calls the stored procedure, which performs inventory validation, stock deduction and order insertion transactionally.

Actual purchases should use place_order().
