### ORDER DAO CRUD

Created order: 1
Fetched customer: CRUD Test Customer
Updated: True
Updated status: SHIPPED
Deleted: True

### TRANSACTION ROLLBACK

Stock before: 300
Order rejected: Insufficient stock.
Stock after: 300
Stock unchanged: True

### SQL INJECTION DEMONSTRATION

Unsafe query returned: 2 rows
Parameterized query returned: 0 rows

### VIEW FETCH METHODS

fetchone(): One order record
fetchmany(3): Up to three order records
fetchall() count: Total matching order records

### CONCURRENT ORDER PROCESSING

Orders submitted: 20
Orders completed: 20
Unique order IDs: 20


## Execution: driver.py

RUNNING ORDER SERVICE TESTS

Connection test passed
Create and get tests passed
Update and delete tests passed
Stored procedure test passed
Rollback test passed
List test passed

All tests passed
