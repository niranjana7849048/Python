# Sample Console Output

```text
===============================================================
                         SALES INVOICE
===============================================================
Invoice Number : INV-2026-001
Customer       : Niranjana K
---------------------------------------------------------------
Description                Quantity    Unit Price        Amount
---------------------------------------------------------------
Laptop                           2     55,000.00    110,000.00
Wireless Mouse                   3        750.00      2,250.00
Keyboard                         2      1,500.00      3,000.00
Monitor                          1     12,500.00     12,500.00
---------------------------------------------------------------
                                         Subtotal Rs. 127,750.00
                                        Tax (18%) Rs.  22,995.00
===============================================================
                                      GRAND TOTAL Rs. 150,745.00
===============================================================

OBJECT REPRESENTATIONS

str(invoice):
Invoice INV-2026-001 for Niranjana K: Rs. 150,745.00

repr(invoice):
Invoice(invoice_number='INV-2026-001', customer_name='Niranjana K', lines=[...])

repr(invoice line):
InvoiceLine(description='Laptop', quantity=2, unit_price=55000.0)

PROTOCOL DEMONSTRATION
[Invoice text output]
Invoice total: Rs. 150,745.00

STRING BUILDING PERFORMANCE
-------------------------------------------------------
Method                 Time (seconds)
-------------------------------------------------------
+=                     <runtime-dependent>
join()                 <runtime-dependent>
StringIO               <runtime-dependent>
-------------------------------------------------------
All three methods produced identical output.
Number of line items: 1000

FINAL TAX RATE
Tax rate: 18%
```

Timing values vary by machine and Python runtime. The actual program prints the measured values.

The invoice line output and timing values above are illustrative. The program output is authoritative.
