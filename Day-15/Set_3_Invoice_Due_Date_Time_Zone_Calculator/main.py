
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo


AS_OF_DATE = date(2026, 12, 3)

HOLIDAYS = {
    date(2026, 12, 7),
    date(2026, 12, 25)
}


@dataclass
class Invoice:
    invoice_id: str
    customer: str
    amount: float
    invoice_date: date
    issued_at_utc: datetime

    @property
    def due_date(self):
        return self.invoice_date + timedelta(days=30)

    def overdue_days(self, as_of_date):
        return max((as_of_date - self.due_date).days, 0)


def calculate_due_date(invoice_date):
    return invoice_date + timedelta(days=30)


def calculate_overdue_days(due_date, as_of_date):
    return max((as_of_date - due_date).days, 0)


def convert_timestamp(timestamp, target_timezone):
    if timestamp.tzinfo is None:
        raise ValueError("Timestamp must be timezone-aware")

    utc_timestamp = timestamp.astimezone(timezone.utc)
    return utc_timestamp.astimezone(ZoneInfo(target_timezone))


def next_working_day(start_date, holidays):
    result = start_date + timedelta(days=1)

    while result.weekday() >= 5 or result in holidays:
        result += timedelta(days=1)

    return result


def find_invoice_by_id(invoices, invoice_id) -> Invoice | None:
    for invoice in invoices:
        if invoice.invoice_id == invoice_id:
            return invoice

    return None


def display_invoice(invoice: Invoice | None):
    if invoice is None:
        print("Invoice not found")
        return

    print(f"Invoice ID: {invoice.invoice_id}")
    print(f"Customer: {invoice.customer}")
    print(f"Amount: Rs.{invoice.amount:,.2f}")
    print(f"Invoice Date: {invoice.invoice_date}")
    print(f"Due Date: {invoice.due_date}")
    print(f"Overdue Days: {invoice.overdue_days(AS_OF_DATE)}")


def get_overdue_invoices(invoices, as_of_date):
    overdue = [
        invoice for invoice in invoices
        if invoice.due_date < as_of_date
    ]

    return sorted(
        overdue,
        key=lambda invoice: (
            -invoice.overdue_days(as_of_date),
            -invoice.amount
        )
    )


def create_invoices():
    return [
        Invoice(
            "INV101", "Asha", 25000,
            date(2026, 11, 1),
            datetime(2026, 11, 1, 5, 0, tzinfo=timezone.utc)
        ),
        Invoice(
            "INV102", "Ravi", 18000,
            date(2026, 11, 15),
            datetime(2026, 11, 15, 6, 30, tzinfo=timezone.utc)
        ),
        Invoice(
            "INV103", "Meena", 42000,
            date(2026, 10, 20),
            datetime(2026, 10, 20, 8, 0, tzinfo=timezone.utc)
        ),
        Invoice(
            "INV104", "Kiran", 30000,
            date(2026, 11, 3),
            datetime(2026, 11, 3, 4, 0, tzinfo=timezone.utc)
        ),
        Invoice(
            "INV105", "John", 15000,
            date(2026, 9, 30),
            datetime(2026, 9, 30, 10, 0, tzinfo=timezone.utc)
        )
    ]


def demonstrate_due_dates():
    print("\nDUE DATE CALCULATIONS")

    invoice_date = date(2026, 11, 1)
    due_date = calculate_due_date(invoice_date)

    print("Invoice Date:", invoice_date)
    print("Due Date:", due_date)

    print(
        "Overdue Days:",
        calculate_overdue_days(due_date, AS_OF_DATE)
    )


def demonstrate_timezones(invoices):
    print("\nTIME-ZONE CONVERSIONS")

    zones = [
        "UTC",
        "Asia/Kolkata",
        "America/New_York"
    ]

    timestamp = invoices[0].issued_at_utc

    for zone in zones:
        converted = convert_timestamp(timestamp, zone)
        print(f"{zone}: {converted.isoformat()}")


def demonstrate_working_days():
    print("\nNEXT WORKING DAY CALCULATIONS")

    test_dates = [
        date(2026, 12, 4),
        date(2026, 12, 5),
        date(2026, 12, 6),
        date(2026, 12, 6),
        date(2026, 12, 24)
    ]

    for start_date in test_dates:
        result = next_working_day(start_date, HOLIDAYS)
        print(f"After {start_date}: {result}")


def demonstrate_invoice_lookup(invoices):
    print("\nINVOICE LOOKUP")

    invoice = find_invoice_by_id(invoices, "INV103")
    display_invoice(invoice)

    missing_invoice = find_invoice_by_id(invoices, "INV999")
    display_invoice(missing_invoice)


def demonstrate_overdue_sorting(invoices):
    print("\nOVERDUE INVOICES")

    overdue = get_overdue_invoices(invoices, AS_OF_DATE)

    for invoice in overdue:
        print(
            f"{invoice.invoice_id} | "
            f"{invoice.customer} | "
            f"Overdue: {invoice.overdue_days(AS_OF_DATE)} days | "
            f"Amount: Rs.{invoice.amount:,.2f}"
        )


def main():
    invoices = create_invoices()

    demonstrate_due_dates()
    demonstrate_timezones(invoices)
    demonstrate_working_days()
    demonstrate_invoice_lookup(invoices)
    demonstrate_overdue_sorting(invoices)


if __name__ == "__main__":
    main()
