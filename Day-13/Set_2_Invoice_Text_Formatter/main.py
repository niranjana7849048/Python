from dataclasses import dataclass
from typing import Final, Protocol
from io import StringIO
from time import perf_counter


TAX_RATE: Final[float] = 0.18


@dataclass
class InvoiceLine:
    description: str
    quantity: int
    unit_price: float

    @property
    def amount(self) -> float:
        return self.quantity * self.unit_price

    def __str__(self) -> str:
        return (
            f"{self.description:<25}"
            f"{self.quantity:>8}"
            f"{self.unit_price:>14,.2f}"
            f"{self.amount:>14,.2f}"
        )

    def __repr__(self) -> str:
        return (
            f"InvoiceLine(description={self.description!r}, "
            f"quantity={self.quantity}, "
            f"unit_price={self.unit_price})"
        )


@dataclass
class Invoice:
    invoice_number: str
    customer_name: str
    lines: list[InvoiceLine]

    @property
    def subtotal(self) -> float:
        return sum(line.amount for line in self.lines)

    @property
    def tax_amount(self) -> float:
        return self.subtotal * TAX_RATE

    @property
    def total(self) -> float:
        return self.subtotal + self.tax_amount

    def __str__(self) -> str:
        return (
            f"Invoice {self.invoice_number} for "
            f"{self.customer_name}: Rs. {self.total:,.2f}"
        )

    def __repr__(self) -> str:
        return (
            f"Invoice(invoice_number={self.invoice_number!r}, "
            f"customer_name={self.customer_name!r}, "
            f"lines={self.lines!r})"
        )

    def format_invoice(self) -> str:
        line_rows = "\n".join(str(line) for line in self.lines)

        template = f"""
===============================================================
                         SALES INVOICE
===============================================================
Invoice Number : {self.invoice_number}
Customer       : {self.customer_name}
---------------------------------------------------------------
{'Description':<25}{'Quantity':>8}{'Unit Price':>14}{'Amount':>14}
---------------------------------------------------------------
{line_rows}
---------------------------------------------------------------
{'Subtotal':>47} Rs. {self.subtotal:>12,.2f}
{'Tax (18%)':>47} Rs. {self.tax_amount:>12,.2f}
===============================================================
{'GRAND TOTAL':>47} Rs. {self.total:>12,.2f}
===============================================================
"""
        return template.strip()


class Printable(Protocol):
    def print_content(self) -> str:
        ...


class InvoicePrinter:
    def __init__(self, invoice: Invoice):
        self.invoice = invoice

    def print_content(self) -> str:
        return self.invoice.format_invoice()


class SummaryPrinter:
    def __init__(self, title: str, amount: float):
        self.title = title
        self.amount = amount

    def print_content(self) -> str:
        return f"{self.title}: Rs. {self.amount:,.2f}"


def print_document(document: Printable):
    print(document.print_content())


def build_with_plus(items: list[str]) -> tuple[str, float]:
    start = perf_counter()

    result = ""
    for item in items:
        result += item

    elapsed = perf_counter() - start
    return result, elapsed


def build_with_join(items: list[str]) -> tuple[str, float]:
    start = perf_counter()

    result = "".join(items)

    elapsed = perf_counter() - start
    return result, elapsed


def build_with_stringio(items: list[str]) -> tuple[str, float]:
    start = perf_counter()

    buffer = StringIO()

    for item in items:
        buffer.write(item)

    result = buffer.getvalue()
    elapsed = perf_counter() - start

    buffer.close()
    return result, elapsed


def compare_string_building():
    items = [
        f"Invoice line {number:04d}: Product description and amount\n"
        for number in range(1, 1001)
    ]

    plus_result, plus_time = build_with_plus(items)
    join_result, join_time = build_with_join(items)
    stringio_result, stringio_time = build_with_stringio(items)

    assert plus_result == join_result == stringio_result

    print("\nSTRING BUILDING PERFORMANCE")
    print("-" * 55)
    print(f"{'Method':<20}{'Time (seconds)':>20}")
    print("-" * 55)
    print(f"{'+=':<20}{plus_time:>20.6f}")
    print(f"{'join()':<20}{join_time:>20.6f}")
    print(f"{'StringIO':<20}{stringio_time:>20.6f}")
    print("-" * 55)
    print("All three methods produced identical output.")
    print("Number of line items:", len(items))


def create_sample_invoice() -> Invoice:
    lines = [
        InvoiceLine("Laptop", 2, 55000.00),
        InvoiceLine("Wireless Mouse", 3, 750.00),
        InvoiceLine("Keyboard", 2, 1500.00),
        InvoiceLine("Monitor", 1, 12500.00)
    ]

    return Invoice(
        invoice_number="INV-2026-001",
        customer_name="Niranjana K",
        lines=lines
    )


def main():
    invoice = create_sample_invoice()

    print(invoice.format_invoice())

    print("\nOBJECT REPRESENTATIONS")
    print("str(invoice):")
    print(str(invoice))

    print("\nrepr(invoice):")
    print(repr(invoice))

    print("\nrepr(invoice line):")
    print(repr(invoice.lines[0]))

    print("\nPROTOCOL DEMONSTRATION")
    invoice_printer = InvoicePrinter(invoice)
    summary_printer = SummaryPrinter(
        "Invoice total",
        invoice.total
    )

    print_document(invoice_printer)
    print_document(summary_printer)

    compare_string_building()

    print("\nFINAL TAX RATE")
    print(f"Tax rate: {TAX_RATE:.0%}")


if __name__ == "__main__":
    main()