
from decimal import Decimal
from concurrent.futures import ThreadPoolExecutor

from main import (
    TransferService,
    get_connection,
    demonstrate_race_condition
)


def get_balance(account_id):

    with get_connection() as connection:

        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                SELECT Balance
                FROM dbo.BankAccounts
                WHERE AccountID = ?
                """,
                account_id
            )

            row = cursor.fetchone()

            if row is None:
                raise ValueError("Account not found.")

            return row[0]

        finally:
            cursor.close()


def test_race_condition():

    demonstrate_race_condition()

    print("Race condition demonstration completed")


def test_successful_transfer():

    service = TransferService()

    source_before = get_balance(101)
    destination_before = get_balance(102)

    result = service.transfer(
        101,
        102,
        Decimal("100.00")
    )

    source_after = get_balance(101)
    destination_after = get_balance(102)

    assert result == "SUCCESS"

    assert source_after == source_before - Decimal("100.00")
    assert destination_after == destination_before + Decimal("100.00")

    print("Successful transfer test passed")


def test_failed_transfer_rollback():

    service = TransferService()

    source_before = get_balance(101)
    destination_before = get_balance(102)

    try:
        service.transfer(
            101,
            102,
            Decimal("9999999.00")
        )

    except ValueError:
        pass

    else:
        raise AssertionError(
            "Insufficient balance was not rejected."
        )

    source_after = get_balance(101)
    destination_after = get_balance(102)

    assert source_before == source_after
    assert destination_before == destination_after

    print("Failed transfer rollback test passed")


def test_stored_procedure():

    service = TransferService()

    status = service.transfer_using_procedure(
        101,
        102,
        Decimal("50.00")
    )

    assert status == "SUCCESS"

    print("Stored procedure OUTPUT test passed")


def test_concurrent_transfers():

    service = TransferService()

    initial_total = (
        get_balance(101)
        + get_balance(102)
        + get_balance(103)
    )

    requests = [
        (101, 102, Decimal("10.00")),
        (102, 103, Decimal("10.00")),
        (103, 101, Decimal("10.00")),
        (101, 103, Decimal("10.00")),
        (102, 101, Decimal("10.00"))
    ] * 4

    def run_transfer(request):

        return service.transfer(*request)

    with ThreadPoolExecutor(max_workers=5) as executor:

        futures = [
            executor.submit(run_transfer, request)
            for request in requests
        ]

        results = [
            future.result()
            for future in futures
        ]

    final_total = (
        get_balance(101)
        + get_balance(102)
        + get_balance(103)
    )

    assert all(result == "SUCCESS" for result in results)
    assert initial_total == final_total

    print("Concurrent transfer test passed")
    print("Transfers completed:", len(results))
    print("Total balance preserved:", final_total)


def run_tests():

    print("RUNNING BANK TRANSFER TESTS\n")

    test_race_condition()
    test_successful_transfer()
    test_failed_transfer_rollback()
    test_stored_procedure()
    test_concurrent_transfers()

    print("\nAll tests passed")


if __name__ == "__main__":
    run_tests()
