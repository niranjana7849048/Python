
import os
import time
import threading
import queue
import pyodbc

from decimal import Decimal
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
from contextlib import contextmanager


CONNECTION_STRING = os.getenv("BANK_DB_CONNECTION_STRING")


# --------------------------------------------------
# DATABASE CONNECTION
# --------------------------------------------------

@contextmanager
def get_connection():

    if not CONNECTION_STRING:
        raise RuntimeError(
            "BANK_DB_CONNECTION_STRING is not configured."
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


# --------------------------------------------------
# PART 1: RACE CONDITION
# --------------------------------------------------

shared_balance = 0
locked_balance = 0

balance_lock = threading.Lock()


def unsafe_deposit(amount):

    global shared_balance

    current = shared_balance
    time.sleep(0.001)

    shared_balance = current + amount


def safe_deposit(amount):

    global locked_balance

    with balance_lock:
        current = locked_balance
        time.sleep(0.001)

        locked_balance = current + amount


def demonstrate_race_condition():

    global shared_balance, locked_balance

    print("\nRACE CONDITION DEMONSTRATION")

    shared_balance = 0
    locked_balance = 0

    with ThreadPoolExecutor(max_workers=20) as executor:
        futures = [
            executor.submit(unsafe_deposit, 100)
            for _ in range(100)
        ]

        for future in futures:
            future.result()

    print("Expected unsafe balance:", 10000)
    print("Actual unsafe balance:", shared_balance)

    with ThreadPoolExecutor(max_workers=20) as executor:
        futures = [
            executor.submit(safe_deposit, 100)
            for _ in range(100)
        ]

        for future in futures:
            future.result()

    print("Expected locked balance:", 10000)
    print("Actual locked balance:", locked_balance)


# --------------------------------------------------
# PART 2: GIL AND EXECUTOR TIMING
# --------------------------------------------------

def io_task():

    time.sleep(0.1)
    return 1


def cpu_task(number):

    total = 0

    for value in range(number):
        total += value * value

    return total


def measure_execution(executor_class, task, count, workers):

    start = time.perf_counter()

    with executor_class(max_workers=workers) as executor:
        futures = [
            executor.submit(task)
            for _ in range(count)
        ]

        results = [
            future.result()
            for future in futures
        ]

    return time.perf_counter() - start, len(results)


def demonstrate_gil():

    print("\nGIL AND EXECUTOR TIMING")

    experiments = [
        ("I/O", io_task),
        ("CPU", lambda: cpu_task(300000))
    ]

    for task_type, task in experiments:

        thread_time, thread_count = measure_execution(
            ThreadPoolExecutor,
            task,
            8,
            4
        )

        process_time, process_count = measure_execution(
            ProcessPoolExecutor,
            task,
            8,
            4
        )

        print(f"\n{task_type}-bound task")
        print("ThreadPoolExecutor:", round(thread_time, 3), "seconds")
        print("ProcessPoolExecutor:", round(process_time, 3), "seconds")
        print("Thread tasks completed:", thread_count)
        print("Process tasks completed:", process_count)


# --------------------------------------------------
# PART 3: TRANSFER SERVICE
# --------------------------------------------------

class TransferService:

    def transfer(self, from_account, to_account, amount):

        amount = Decimal(str(amount))

        if amount <= 0:
            raise ValueError("Transfer amount must be positive.")

        if from_account == to_account:
            raise ValueError("Source and destination must differ.")

        with get_connection() as connection:

            cursor = connection.cursor()

            try:
                cursor.execute(
                    """
                    SELECT AccountID
                    FROM dbo.BankAccounts WITH (UPDLOCK, HOLDLOCK)
                    WHERE AccountID IN (?, ?)
                    ORDER BY AccountID
                    """,
                    from_account,
                    to_account
                )

                accounts = cursor.fetchall()

                if len(accounts) != 2:
                    raise ValueError("One or both accounts do not exist.")

                cursor.execute(
                    """
                    SELECT Balance
                    FROM dbo.BankAccounts
                    WHERE AccountID = ?
                    """,
                    from_account
                )

                source = cursor.fetchone()

                if source is None:
                    raise ValueError("Source account not found.")

                if source[0] < amount:
                    raise ValueError("Insufficient balance.")

                cursor.execute(
                    """
                    UPDATE dbo.BankAccounts
                    SET Balance = Balance - ?
                    WHERE AccountID = ?
                    """,
                    amount,
                    from_account
                )

                cursor.execute(
                    """
                    UPDATE dbo.BankAccounts
                    SET Balance = Balance + ?
                    WHERE AccountID = ?
                    """,
                    amount,
                    to_account
                )

                cursor.execute(
                    """
                    INSERT INTO dbo.Transfers (
                        FromAccountID,
                        ToAccountID,
                        Amount,
                        TransferStatus
                    )
                    VALUES (?, ?, ?, 'SUCCESS')
                    """,
                    from_account,
                    to_account,
                    amount
                )

                return "SUCCESS"

            finally:
                cursor.close()

    def transfer_using_procedure(
        self,
        from_account,
        to_account,
        amount
    ):

        amount = Decimal(str(amount))

        with get_connection() as connection:

            cursor = connection.cursor()

            try:
                cursor.execute(
                    """
                    DECLARE @Result VARCHAR(30);

                    EXEC dbo.usp_TransferMoney
                        @FromAccountID = ?,
                        @ToAccountID = ?,
                        @Amount = ?,
                        @Status = @Result OUTPUT;

                    SELECT @Result;
                    """,
                    from_account,
                    to_account,
                    amount
                )

                result = cursor.fetchone()[0]

                return result

            finally:
                cursor.close()


# --------------------------------------------------
# PART 4: ROLLBACK DEMONSTRATION
# --------------------------------------------------

def demonstrate_transfer_rollback():

    print("\nTRANSFER ROLLBACK DEMONSTRATION")

    service = TransferService()

    with get_connection() as connection:

        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                SELECT Balance
                FROM dbo.BankAccounts
                WHERE AccountID = 101
                """
            )

            before = cursor.fetchone()[0]

        finally:
            cursor.close()

    print("Source balance before:", before)

    try:
        service.transfer(101, 102, Decimal("9999999.00"))

    except ValueError as error:
        print("Transfer rejected:", error)

    with get_connection() as connection:

        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                SELECT Balance
                FROM dbo.BankAccounts
                WHERE AccountID = 101
                """
            )

            after = cursor.fetchone()[0]

        finally:
            cursor.close()

    print("Source balance after:", after)
    print("Balance unchanged:", before == after)


# --------------------------------------------------
# PART 5: STORED PROCEDURE OUTPUT STATUS
# --------------------------------------------------

def demonstrate_stored_procedure():

    print("\nSTORED PROCEDURE DEMONSTRATION")

    service = TransferService()

    try:
        status = service.transfer_using_procedure(
            101,
            102,
            Decimal("100.00")
        )

        print("Transfer status:", status)

    except pyodbc.Error as error:
        print("Database transfer failed:", error)


# --------------------------------------------------
# PART 6: PRODUCER-WORKER QUEUE
# --------------------------------------------------

transfer_queue = queue.Queue()


def producer(requests):

    for request in requests:
        transfer_queue.put(request)

    transfer_queue.put(None)


def worker():

    service = TransferService()

    while True:

        request = transfer_queue.get()

        try:
            if request is None:
                break

            from_account, to_account, amount = request

            try:
                status = service.transfer(
                    from_account,
                    to_account,
                    amount
                )

                print(
                    "Queue transfer:",
                    from_account,
                    "to",
                    to_account,
                    status
                )

            except (ValueError, pyodbc.Error) as error:
                print("Queue transfer failed:", error)

        finally:
            transfer_queue.task_done()


def demonstrate_queue():

    print("\nPRODUCER-WORKER QUEUE")

    requests = [
        (101, 102, Decimal("50.00")),
        (102, 103, Decimal("75.00")),
        (103, 101, Decimal("25.00"))
    ]

    worker_thread = threading.Thread(target=worker)

    producer_thread = threading.Thread(
        target=producer,
        args=(requests,)
    )

    worker_thread.start()
    producer_thread.start()

    producer_thread.join()

    transfer_queue.join()
    worker_thread.join()

    print("All queued transfer requests processed.")


def main():

    demonstrate_race_condition()
    demonstrate_gil()

    demonstrate_transfer_rollback()
    demonstrate_stored_procedure()
    demonstrate_queue()


if __name__ == "__main__":
    main()
