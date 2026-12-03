### Step 1 – All orders

```text
STEP 1 - ALL ORDERS
O1001 | Asha       | Rs. 1200.00 | UPI          | Tamil Nadu
O1002 | Ravi       | Rs.    0.00 | CARD         | Tamil Nadu
O1003 | Meena      | Rs.  950.00 | UPI          | Tamil Nadu
O1004 | Kiran      | Rs.  700.00 | CARD         | Karnataka
O1005 | John       | Rs. 1800.00 | CARD         | Maharashtra
O1006 | Priya      | Rs. 2200.00 | CRYPTO       | Tamil Nadu
O1007 | Arun       | Rs.  800.00 | CARD         | Maharashtra
O1008 | Divya      | Rs. 1500.00 | NETBANKING   | Karnataka
O1009 | Sara       | Rs.  600.00 | CASH         | Tamil Nadu
O1010 | Vijay      | Rs. 2500.00 | UPI          | Karnataka
```

### Step 2 – Valid orders

```text
STEP 2 - VALID ORDERS
O1001 | Asha       | Rs. 1200.00 | UPI          | Tamil Nadu
O1007 | Arun       | Rs.  800.00 | CARD         | Maharashtra
O1008 | Divya      | Rs. 1500.00 | NETBANKING   | Karnataka
O1009 | Sara       | Rs.  600.00 | CASH         | Tamil Nadu
Valid orders: 4
Rejected orders: 6
```

### Step 3 – Rule combinators

```text
STEP 3 - COMBINATOR DEMONSTRATION
O1002: amount OR stock: True
O1002: amount is invalid: True
```

### Step 4 – Map and reduce

```text
STEP 4 - MAP AND REDUCE
O1001: Rs.1260.00
O1007: Rs.864.00
O1008: Rs.1650.00
O1009: Rs.630.00
Total payable: Rs.4404.00
Highest order value: O1008 (Rs.1500.00)
```

### Step 5 – Partial tax calculators

```text
STEP 5 - PARTIAL TAX CALCULATORS
Tamil Nadu: Rs.50.00 tax on Rs.1000
Maharashtra: Rs.80.00 tax on Rs.1000
Karnataka: Rs.100.00 tax on Rs.1000
```

### Step 6 – Safe order lookup

```text
STEP 6 - SAFE ORDER LOOKUP
Found: O1008 | Divya      | Rs. 1500.00 | NETBANKING   | Karnataka
Order O9999 not found
```

## Driver execution

Run:

```powershell
python driver.py
```

Expected output:

```text
All Set 1 tests passed.
Input orders: 10
Valid orders: 4
Rejected orders: 6
Total payable: Rs.4404.00
Safe lookup tests passed.
```
