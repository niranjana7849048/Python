# Set 2 – Utility Billing Calculator
## Test Cases and Expected Results

### Slab Boundary Tests

| Units | Calculation | Energy Charge |
|---:|---|---:|
| 100 | 100 × 1.50 | 150.00 |
| 101 | 150 + (1 × 2.50) | 152.50 |
| 200 | 150 + (100 × 2.50) | 400.00 |
| 201 | 400 + (1 × 4.00) | 404.00 |
| 400 | 400 + (200 × 4.00) | 1,200.00 |
| 401 | 1,200 + (1 × 6.00) | 1,206.00 |

### Category Tests

| Category | Fixed Charge |
|---|---:|
| Domestic | 50.00 |
| Commercial | 150.00 |
| Industrial | 300.00 |
| Invalid | Error |

### Additional Tests

| Test | Input | Expected Result |
|---|---|---|
| Negative units | -10 | Rejected |
| Zero units | 0 | Energy charge = 0 |
| Late payment | True | 5% surcharge |
| Online payment | True | 2% rebate |
| Both conditions | Late + online | Surcharge and rebate applied |
| Invalid manual input | abc | Error message and retry |
| Quit manual input | q | Reading loop terminates |

### Billing Formula

- Energy charge = slab-based amount.
- Subtotal = energy charge + fixed charge.
- Late surcharge = 5% of subtotal, when applicable.
- Online rebate = 2% of subtotal plus surcharge, when applicable.
- Final bill = subtotal + surcharge − rebate.
