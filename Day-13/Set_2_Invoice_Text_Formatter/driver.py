from main import (
    Invoice,
    InvoiceLine,
    InvoicePrinter,
    SummaryPrinter,
    print_document,
    compare_string_building,
    TAX_RATE
)


def test_invoice_line():
    line = InvoiceLine(
        "Laptop",
        2,
        55000.00
    )

    assert line.amount == 110000.00

    print("InvoiceLine amount test passed.")
    print("Line representation:", repr(line))


def test_invoice_calculation():
    lines = [
        InvoiceLine("Laptop", 2, 55000.00),
        InvoiceLine("Mouse", 3, 750.00)
    ]

    invoice = Invoice(
        "INV-TEST-001",
        "Test Customer",
        lines
    )

    expected_subtotal = 112250.00
    expected_tax = expected_subtotal * 0.18
    expected_total = expected_subtotal + expected_tax

    assert invoice.subtotal == expected_subtotal
    assert invoice.tax_amount == expected_tax
    assert invoice.total == expected_total

    print("\nInvoice calculation tests passed.")
    print(f"Subtotal: Rs. {invoice.subtotal:,.2f}")
    print(f"Tax: Rs. {invoice.tax_amount:,.2f}")
    print(f"Total: Rs. {invoice.total:,.2f}")


def test_printable_protocol():
    invoice = Invoice(
        "INV-TEST-002",
        "Protocol Customer",
        [InvoiceLine("Keyboard", 1, 1500.00)]
    )

    invoice_printer = InvoicePrinter(invoice)
    summary_printer = SummaryPrinter(
        "Test amount",
        1500.00
    )

    print("\nPrintable Protocol Tests")

    print_document(invoice_printer)
    print_document(summary_printer)


def test_tax_rate():
    assert TAX_RATE == 0.18
    print("\nTax rate test passed:", TAX_RATE)


def main():
    print("INVOICE TEXT FORMATTER TEST DRIVER")
    print("=" * 45)

    test_invoice_line()
    test_invoice_calculation()
    test_printable_protocol()
    test_tax_rate()

    print("\nSTRING BUILDING BENCHMARK")
    compare_string_building()

    print("\nAll tests completed.")


if __name__ == "__main__":
    main()