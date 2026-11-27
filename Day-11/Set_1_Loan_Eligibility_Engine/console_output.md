# Set 1 – Loan Eligibility Engine
## Sample Console Output

```text
Applicant Bala: Invalid negative age.
Applicant Charan: Income must be greater than zero.
Applicant Deepa: Credit score must be between 300 and 900.
Daily approval limit of 3 reached.

LOAN ELIGIBILITY DECISION TABLE
----------------------------------------------------------------------------------------------------
ID   Name        Age     Income      Credit    Status      Product             Rate
----------------------------------------------------------------------------------------------------
1    Asha        25      60000.00    780       Approved    Preferred Loan      9.00
5    Eshan       19      50000.00    720       Rejected    Not Applicable      0.00
6    Farah       40      50000.00    680       Approved    Basic Loan          12.00
7    Gokul       50      50000.00    820       Rejected    Not Applicable      0.00
8    Hema        35      80000.00    640       Rejected    Not Applicable      0.00
9    Ishan       30      40000.00    750       Rejected    Not Applicable      0.00
10   Jaya        35      80000.00    820       Approved    Premium Loan        8.00
----------------------------------------------------------------------------------------------------
Total applicants submitted: 10
Applicants evaluated: 7
Approved applications: 3
Rejected applications: 4
```

## Observation

- Three invalid applicants are excluded from the decision table.
- Seven applicants are evaluated.
- Three applicants are approved.
- Processing stops after the third approval.
- Applicants are processed in the order supplied.
```