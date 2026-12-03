
from datetime import date, datetime, timezone
from zoneinfo import ZoneInfo

from main import (
    AS_OF_DATE,
    HOLIDAYS,
    calculate_due_date,
    calculate_overdue_days,
    convert_timestamp,
    create_invoices,
    find_invoice_by_id,
    get_overdue_invoices,
    next_working_day
)


def test_due_date_calculation():
    due_date = calculate_due_date(date(2026, 11, 1))
    assert due_date == date(2026, 12, 1)

    assert calculate_overdue_days(
        due_date, date(2026, 12, 1)
    ) == 0

    assert calculate_overdue_days(
        due_date, date(2026, 12, 2)
    ) == 1

    assert calculate_overdue_days(
        due_date, date(2026, 12, 3)
    ) == 2

    assert calculate_overdue_days(
        due_date, date(2026, 11, 30)
    ) == 0

    print("Due-date boundary tests passed")


def test_timezone_conversion():
    timestamp = datetime(
        2026, 12, 3, 12, 0,
        tzinfo=timezone.utc
    )

    kolkata = convert_timestamp(
        timestamp, "Asia/Kolkata"
    )

    new_york = convert_timestamp(
        timestamp, "America/New_York"
    )

    assert kolkata.hour == 17
    assert kolkata.minute == 30

    assert new_york.hour == 7
    assert new_york.minute == 0

    assert new_york.utcoffset().total_seconds() == -18000

    print("UTC, Kolkata and New York conversion tests passed")


def test_dst_boundary():
    before_dst = datetime(
        2026, 3, 8, 6, 30,
        tzinfo=timezone.utc
    )

    after_dst = datetime(
        2026, 3, 8, 7, 30,
        tzinfo=timezone.utc
    )

    before = convert_timestamp(
        before_dst, "America/New_York"
    )

    after = convert_timestamp(
        after_dst, "America/New_York"
    )

    assert before.hour == 1
    assert before.utcoffset().total_seconds() == -18000

    assert after.hour == 3
    assert after.utcoffset().total_seconds() == -14400

    print("Daylight-saving boundary tests passed")


def test_naive_datetime_rejection():
    naive_timestamp = datetime(2026, 12, 3, 12, 0)

    try:
        convert_timestamp(
            naive_timestamp, "Asia/Kolkata"
        )
    except ValueError:
        print("Naive datetime rejection test passed")
    else:
        raise AssertionError("Naive datetime should be rejected")


def test_working_day_calculation():
    assert next_working_day(
        date(2026, 12, 4), HOLIDAYS
    ) == date(2026, 12, 8)

    assert next_working_day(
        date(2026, 12, 5), HOLIDAYS
    ) == date(2026, 12, 8)

    assert next_working_day(
        date(2026, 12, 6), HOLIDAYS
    ) == date(2026, 12, 8)

    assert next_working_day(
        date(2026, 12, 7), HOLIDAYS
    ) == date(2026, 12, 8)

    assert next_working_day(
        date(2026, 12, 24), HOLIDAYS
    ) == date(2026, 12, 28)

    print("Weekend and holiday tests passed")


def test_invoice_lookup():
    invoices = create_invoices()

    invoice = find_invoice_by_id(invoices, "INV103")
    assert invoice is not None
    assert invoice.customer == "Meena"

    missing = find_invoice_by_id(invoices, "INV999")
    assert missing is None

    print("Invoice lookup and None-handling tests passed")


def test_overdue_sorting():
    invoices = create_invoices()

    overdue = get_overdue_invoices(invoices, AS_OF_DATE)

    assert [
        invoice.invoice_id for invoice in overdue
    ] == ["INV105", "INV103", "INV101"]

    print("Overdue invoice sorting tests passed")


def run_tests():
    print("RUNNING INVOICE CALCULATOR TESTS\n")

    test_due_date_calculation()
    test_timezone_conversion()
    test_dst_boundary()
    test_naive_datetime_rejection()
    test_working_day_calculation()
    test_invoice_lookup()
    test_overdue_sorting()

    print("\nAll tests passed")


if __name__ == "__main__":
    run_tests()
