# Set 2 – Vehicle Rental System
## Sample Console Output

```text
VEHICLE RENTAL REPORT
------------------------------------------------------------------------------------------
ID    Customer       Vehicle     Registration    Days    Late          Amount
------------------------------------------------------------------------------------------
1     Arun           Car         TN01AB1234      3       1            8000.00
2     Bala           Bike        TN02CD5678      2       0            1600.00
3     Charan         Van         TN03EF9012      4       2           17600.00
4     Deepa          Car         TN04GH3456      1       0            2500.00
5     Eshan          Bike        TN05IJ7890      5       1            4150.00
6     Farah          Van         TN06KL2345      2       1            8800.00
------------------------------------------------------------------------------------------
Total rentals: 6
Total revenue: 42650.00
```

## Revenue Calculation

| Vehicle | Daily Rate | Rental Days | Late Days | Total |
|---|---:|---:|---:|---:|
| Car | 2,500 | 3 | 1 | 8,000 |
| Bike | 800 | 2 | 0 | 1,600 |
| Van | 4,000 | 4 | 2 | 17,600 |
| Car | 2,500 | 1 | 0 | 2,500 |
| Bike | 800 | 5 | 1 | 4,150 |
| Van | 4,000 | 2 | 1 | 8,800 |
| **Total** | | | | **42,650** |

Late fees are calculated per extra day and added to the normal rental charge.
