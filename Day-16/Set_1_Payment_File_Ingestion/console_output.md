PAYMENT FILE INGESTION

Input rows: 200
Successful payments: 190
Failed payments: 10

FAILURES BY ERROR TYPE

InvalidAmountError: 5
ValueError: 2
KeyError: 1
ReconciliationError: 1

TOTAL AMOUNT BY PAYMENT MODE

CARD: Rs.XXX.XX
NETBANKING: Rs.XXX.XX
UPI: Rs.XXX.XX
WALLET: Rs.XXX.XX

Generated files:
payments.csv
audit.log
error_summary.txt

EXCEPTION HANDLING ANTI-PATTERNS

Before: bare except catches every exception.
After: catch only the expected exception types.
Before: pass silently hides failures.
After: log the error and continue processing.


## driver.py

RUNNING PAYMENT INGESTION TESTS

200-row CSV input test passed
Valid payment test passed
Invalid amount and exception chaining test passed
Missing field test passed
Custom exception hierarchy test passed
Audit context manager test passed
Full payment ingestion test passed

All tests passed
