### Step 1 – Student fee details

```text
STEP 1 - STUDENT FEE DETAILS
S101 | Asha       | Rs.100,000.00
S102 | Ravi       | Rs.80,000.00
S103 | Meena      | Rs.90,000.00
S104 | Kiran      | Rs.75,000.00
S105 | John       | Rs.110,000.00
```

### Step 2 – Callable discount rules

```text
STEP 2 - CALLABLE DISCOUNT RULES
Early-bird: 10%
Sibling: 5%
Scholarship: 20%
```

### Discount application order

```text
DISCOUNT APPLICATION ORDER
Starting fee: Rs.100,000.00
Early-bird (10%): Rs.100,000.00 -> Rs.90,000.00
Sibling (5%): Rs.90,000.00 -> Rs.85,500.00
Scholarship (20%): Rs.85,500.00 -> Rs.68,400.00
Final fee: Rs.68,400.00
Final fee with reversed order: Rs.68,400.00
```

### Step 3 – Procedural and functional results

```text
STEP 3 - PROCEDURAL AND FUNCTIONAL RESULTS
Procedural results:
Asha      : Rs.68,400.00
Ravi      : Rs.72,000.00
Meena     : Rs.68,400.00
Kiran     : Rs.75,000.00
John      : Rs.94,050.00

Functional results:
Asha      : Rs.68,400.00
Ravi      : Rs.72,000.00
Meena     : Rs.68,400.00
Kiran     : Rs.75,000.00
John      : Rs.94,050.00

Results match: True
```

### Bound methods and constructor references

```text
BOUND METHODS AND CONSTRUCTOR REFERENCES
Sorted by bound method:
S101 | Asha       | Rs.100,000.00
S105 | John       | Rs.110,000.00
S104 | Kiran      | Rs.75,000.00
S103 | Meena      | Rs.90,000.00
S102 | Ravi       | Rs.80,000.00

Fees using bound method: [100000, 80000, 90000, 75000, 110000]
Uppercase names using bound method: ['ASHA', 'RAVI', 'MEENA', 'KIRAN', 'JOHN']

Created using constructor reference:
S106 | Anu        | Rs.60,000.00
S107 | Dev        | Rs.65,000.00
```

### Dictionary dispatch table

```text
DICTIONARY DISPATCH TABLE
name: ASHA
fee: Rs.100,000.00
summary: S101 | Asha       | Rs.100,000.00
```

### Closure late-binding problem

```text
CLOSURE LATE-BINDING PROBLEM
Incorrect results: [700.0, 700.0, 700.0]
Correct results: [900.0, 800.0, 700.0]
```

## Driver execution

Run:

```powershell
python driver.py
```

Expected output:

```text
All Set 2 tests passed.
Students tested: 5
Final fee after all discounts: Rs.68,400.00
Procedural and functional results match.
Bound method and constructor tests passed.
Closure late-binding fix passed.
```
