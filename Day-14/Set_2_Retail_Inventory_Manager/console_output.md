
### Step 1 – Add products

```text
STEP 1 - ADD PRODUCTS
Added P101 - Keyboard
Added P102 - Mouse
Added P103 - Monitor
Added P104 - USB Cable
Added P105 - Headphones
Added P106 - Notebook
Added P107 - Pen Set
Added P108 - Desk Lamp
Total products: 8
```

### Step 2 – Update stock

```text
STEP 2 - UPDATE STOCK
P102 stock updated to 10
```

### Step 3 – Remove product

```text
STEP 3 - REMOVE PRODUCT
P108 removed
```

### Step 4 – Low-stock products

```text
STEP 4 - LOW-STOCK PRODUCTS
P104    | USB Cable          | Accessories  |     3 | Rs.  250.00
P105    | Headphones         | Electronics  |     5 | Rs. 1800.00
```

### Step 5 – Sorted inventory

```text
STEP 5 - SORTED INVENTORY
P104    | USB Cable          | Accessories  |     3 | Rs.  250.00
P101    | Keyboard           | Electronics  |    12 | Rs. 1200.00
P102    | Mouse              | Electronics  |    10 | Rs.  650.00
P103    | Monitor            | Electronics  |     8 | Rs. 9500.00
P105    | Headphones         | Electronics  |     5 | Rs. 1800.00
P106    | Notebook           | Stationery   |    20 | Rs.   60.00
P107    | Pen Set            | Stationery   |     7 | Rs.  120.00
```

### Step 6 – total_ordering

```text
STEP 6 - TOTAL_ORDERING DEMONSTRATION
product_a < product_b: True
product_a > product_b: False
product_a == product_b: False
```

### Step 7 – Recent activity log

```text
STEP 7 - RECENT ACTIVITY LOG
Added P101: 12 units
Added P102: 4 units
Added P103: 8 units
Added P104: 3 units
Added P105: 5 units
Added P106: 20 units
Added P107: 7 units
Added P108: 2 units
Updated P102: 4 -> 10
Removed P108
```

### Step 8 – Generic repository

```text
STEP 8 - GENERIC REPOSITORY
Products in repository: 7
Suppliers in repository: 2
Product lookup: P101
Supplier lookup: Supplier(supplier_id='S101', name='TechSource', contact='9876543210')
```

### Step 9 – Integer caching

```text
STEP 9 - INTEGER CACHING
Small integers: True
Large integers: False
Large integer values equal: True
```

The integer identity results shown are typical of CPython. Integer caching and object identity are implementation details, not a portable guarantee.

Run the tests:

```powershell
python driver.py
```

Expected test summary:

```text
All Set 2 tests passed.
Initial products: 8
Products after removal: 7
Low-stock products: 2
Recent activity entries: 10
Product repository: 1 item
Supplier repository: 1 item
```
