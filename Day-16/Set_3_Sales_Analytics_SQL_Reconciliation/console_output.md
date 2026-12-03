SALES ANALYTICS AND SQL RECONCILIATION

Rejected: Missing unit price at line 12

SALES DATA QUALITY

Input records: 12
Valid records: 11
Rejected records: 1

REVENUE PER CATEGORY

Books: Rs.1,500.00
Electronics: Rs.6,000.00
Grocery: Rs.1,200.00

TOP 3 CUSTOMERS

Ravi: Rs.2,800.00
Kiran: Rs.2,000.00
Asha: Rs.1,400.00

HIGH VALUE ORDERS (Rs.1000 AND ABOVE)

O100: Rs.1,400.00
O101: Rs.1,500.00
O104: Rs.2,000.00
O110: Rs.1,000.00

LOW VALUE ORDERS (BELOW Rs.1000)

O102: Rs.500.00
O103: Rs.600.00
O105: Rs.300.00
O106: Rs.500.00
O107: Rs.500.00
O108: Rs.400.00

MONTH-WISE SALES

2026-01: Rs.2,900.00
2026-02: Rs.3,100.00
2026-03: Rs.2,100.00
2026-04: Rs.1,000.00

REPEAT CUSTOMERS

Asha: 3 orders
Ravi: 3 orders

AVERAGE BASKET VALUE
Rs.910.00

AVERAGE ORDER VALUE
Rs.910.00

REGION → CITY → ORDER COUNT

South: {'Chennai': 3, 'Bengaluru': 3}
West: {'Mumbai': 1, 'Pune': 1}
North: {'Delhi': 2}

CATEGORY ITEM COUNTS

Books: 4
Electronics: 5
Grocery: 3

TOTAL REVENUE
Rs.9,100.00


## driver.py

RUNNING SALES ANALYTICS TESTS

Rejected: Missing unit price at line 12
Data quality and pipeline continuation test passed
Revenue per category test passed
Top-N customers test passed
High and low value order partition test passed
Month-wise sales test passed
Repeat customer test passed
Average basket test passed
Nested regional grouping test passed

All tests passed
