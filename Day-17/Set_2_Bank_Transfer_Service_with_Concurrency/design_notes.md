
# Design Notes – Bank Transfer Service with Concurrency

## 1. Business Requirement

The bank transfer service must support multiple transfers running simultaneously without corrupting account balances.

It must ensure:

- Correct debit and credit operations.
- No negative account balance.
- Transaction rollback on failure.
- Safe concurrent execution.
- Reliable processing of queued requests.

## 2. Race Condition

A race condition occurs when multiple threads access and modify shared data without proper synchronization.

Example:

Two threads read the same balance of 1000.

Both add 100.

Both write 1100.

The expected balance is 1200, but the actual balance becomes 1100.

One update is lost.

## 3. Fix Using threading.Lock

A Lock ensures only one thread can execute the protected section at a time.

Example:

    with balance_lock:
        locked_balance += amount

The lock prevents simultaneous modifications.

Expected final balance:

100 deposits × 100 = 10000.

## 4. GIL – Global Interpreter Lock

The GIL is a mechanism in standard CPython that allows only one thread at a time to execute Python bytecode within a process.

### I/O-bound operations

Examples:

- Database queries.
- Network requests.
- File operations.

Threads are useful because a thread can wait for I/O while another thread runs.

### CPU-bound operations

Examples:

- Large mathematical calculations.
- Image processing.
- Data transformations.

In standard GIL-enabled CPython, threads generally do not provide parallel execution of Python bytecode.

ProcessPoolExecutor uses separate processes, allowing CPU work to execute in parallel across CPU cores.

Actual performance depends on task size, process startup and communication overhead.

## 5. ThreadPoolExecutor

ThreadPoolExecutor manages a pool of worker threads.

It is suitable for:

- Concurrent database operations.
- Network requests.
- Other I/O-bound tasks.

The example measures execution time for I/O-bound and CPU-bound work.

## 6. ProcessPoolExecutor

ProcessPoolExecutor manages separate processes.

It is useful for CPU-bound tasks because separate processes can execute Python code in parallel.

It has additional memory and process communication overhead.

## 7. TransferService

TransferService performs:

1. Database connection.
2. Account validation.
3. Balance validation.
4. Debit operation.
5. Credit operation.
6. Transfer history insertion.
7. Transaction commit.

If any operation fails, the context manager rolls back the transaction.

## 8. Database Transactions

A bank transfer must be atomic.

Either both debit and credit operations succeed, or neither should be applied.

Example:

Source balance = 10000
Destination balance = 5000
Transfer amount = 1000

After successful transfer:

Source balance = 9000
Destination balance = 6000

If the transfer fails, both balances must remain unchanged.

## 9. Stored Procedure with OUTPUT Parameter

The stored procedure usp_TransferMoney accepts:

- Source account ID.
- Destination account ID.
- Transfer amount.
- OUTPUT status.

Possible statuses:

| Status | Meaning |
|---|---|
| SUCCESS | Transfer completed |
| INVALID_AMOUNT | Amount is invalid |
| SAME_ACCOUNT | Both accounts are identical |
| FAILED | Transfer failed |

Python retrieves the OUTPUT status through a SQL variable and SELECT statement.

## 10. Queue and Producer-Worker Pattern

queue.Queue provides thread-safe communication between producers and consumers.

Producer:
- Creates transfer requests.
- Places requests into the queue.

Worker:
- Reads requests.
- Calls TransferService.
- Handles errors.
- Marks each task as completed.

This separates request submission from database execution.

## 11. Concurrency and Database Safety

The in-memory Lock protects shared Python data.

It does not protect database rows.

Database transactions and SQL Server locks protect account balances during concurrent transfers.

The database must enforce the actual financial consistency rules because multiple application processes may access the same accounts.
