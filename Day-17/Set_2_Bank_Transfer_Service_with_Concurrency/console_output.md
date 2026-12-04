Expected unsafe balance: 10000
Actual unsafe balance: May be less than 10000

Expected locked balance: 10000
Actual locked balance: 10000

### GIL AND EXECUTOR TIMING

I/O-bound task

ThreadPoolExecutor: Measured execution time
ProcessPoolExecutor: Measured execution time

CPU-bound task

ThreadPoolExecutor: Measured execution time
ProcessPoolExecutor: Measured execution time

### TRANSFER ROLLBACK DEMONSTRATION

Source balance before: 10000.00
Transfer rejected: Insufficient balance.
Source balance after: 10000.00
Balance unchanged: True

### STORED PROCEDURE DEMONSTRATION

Transfer status: SUCCESS

### PRODUCER-WORKER QUEUE

Queue transfer: 101 to 102 SUCCESS
Queue transfer: 102 to 103 SUCCESS
Queue transfer: 103 to 101 SUCCESS

All queued transfer requests processed.


## Execution: driver.py

RUNNING BANK TRANSFER TESTS

Race condition demonstration completed
Successful transfer test passed
Failed transfer rollback test passed
Stored procedure OUTPUT test passed
Concurrent transfer test passed

All tests passed
