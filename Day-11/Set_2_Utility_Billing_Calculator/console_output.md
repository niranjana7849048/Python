# Set 2 – Utility Billing Calculator
## Sample Console Output

ELECTRICITY BILL
----------------------------------------
Units consumed:              150.00
Category:                   domestic
Energy charge:               275.00
Fixed charge:                 50.00
Late surcharge:                0.00
Online rebate:                 6.50
----------------------------------------
Final bill:                  318.50

12-MONTH ELECTRICITY STATEMENT
-------------------------------------------------------
Month            Units       Bill Amount
-------------------------------------------------------
1                 80.00            170.00
2                120.00            250.00
3                175.00            387.50
4                220.00            650.00
5                300.00            970.00
6                350.00           1170.00
7                410.00           1256.00
8                450.00           1496.00
9                390.00           1330.00
10               250.00            770.00
11               180.00            500.00
12               100.00            200.00
-------------------------------------------------------

MANUAL READING INPUT
Enter units (or q to finish): 125
Enter units (or q to finish): abc
Invalid input. Enter a numeric reading or q.
Enter units (or q to finish): -20
Invalid reading. Units cannot be negative.
Enter units (or q to finish): 200
Enter units (or q to finish): q
Valid readings received: 2
Recorded consumption: 125.00 units
Recorded consumption: 200.00 units
```

## Observation

- Four consumption slabs are calculated using if-elif conditions.
- match-case selects the consumer's fixed charge.
- Late surcharge and online rebate are applied independently.
- A for loop generates the 12-month statement.
- A while loop accepts readings until the user enters q.
- Invalid readings are rejected.