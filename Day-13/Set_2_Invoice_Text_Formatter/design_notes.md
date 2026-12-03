# Invoice Text Formatter – Design Notes

## 1. String Building Methods

The program creates 1,000 invoice line strings using three approaches.

| Method | Description |
|---|---|
| `+=` | Repeatedly appends strings |
| `''.join()` | Combines all strings into one result |
| `io.StringIO` | Writes strings into an in-memory text buffer |

`perf_counter()` measures elapsed time for each method.

All three results are compared to ensure they produce identical text.

### Performance considerations

- Repeated `+=` can result in repeated string allocations and copying.
- `join()` is generally efficient when all parts are already available.
- `StringIO` is useful when text is generated incrementally.

Actual performance depends on Python version, input size, and runtime environment. No fixed timing result should be assumed.

## 2. Invoice Formatting

The invoice uses:

- f-strings for dynamic values.
- Alignment specifications such as `<` and `>`.
- Thousands separators using `,`.
- Two decimal places using `.2f`.
- A triple-quoted template for the invoice layout.
- The rupee symbol represented as `Rs.` in the output.

Example:

```python
f"{amount:>12,.2f}"
```

This right-aligns the amount, includes thousands separators, and displays two decimal places.

## 3. Dunder Methods

Both `InvoiceLine` and `Invoice` implement `__str__()` and `__repr__()`.

| Method | Purpose |
|---|---|
| `__str__()` | Human-readable representation |
| `__repr__()` | Developer-oriented representation |

`print(invoice)` calls `__str__()` when it is available.

`repr(invoice)` explicitly calls `__repr__()`.

The representation of an invoice line is also useful when inspecting a list of line objects.

## 4. typing.Final

The tax rate is declared as:

```python
from typing import Final

TAX_RATE: Final[float] = 0.18
```

`Final` tells static type checkers that the variable should not be reassigned.

For example:

```python
TAX_RATE = 0.20
```

A type checker such as mypy or Pyright should report that a Final variable cannot be reassigned.

Important: `Final` does not enforce immutability at runtime. Python itself will still allow the assignment unless another mechanism is used.

## 5. Protocol

`Printable` defines a structural interface:

```python
class Printable(Protocol):
    def print_content(self) -> str:
        ...
```

Two unrelated classes implement this method:

- `InvoicePrinter`
- `SummaryPrinter`

Neither class inherits from `Printable`.

Both can be passed to `print_document()` because they provide the required method.

This demonstrates structural typing.

## 6. Invoice Calculations

The invoice subtotal is calculated by adding all line amounts.

\[
\text{Line Amount} = \text{Quantity} \times \text{Unit Price}
\]

\[
\text{Tax} = \text{Subtotal} \times 0.18
\]

\[
\text{Grand Total} = \text{Subtotal} + \text{Tax}
\]

For the sample invoice:

- Subtotal: ₹127,750.00
- Tax at 18%: ₹22,995.00
- Grand total: ₹150,745.00

## 7. Concepts Demonstrated

- String concatenation
- `join()`
- `io.StringIO`
- `perf_counter()`
- f-strings
- String alignment and formatting
- Triple-quoted strings
- `__str__`
- `__repr__`
- `typing.Final`
- `typing.Protocol`
- Dataclasses
