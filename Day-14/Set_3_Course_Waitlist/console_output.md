### Step 1 – Registration data

```text
STEP 1 - REGISTRATION DATA
Total registrations: 14
```

### Step 2 – Duplicate removal

```text
STEP 2 - DUPLICATE REMOVAL
Original registrations: 14
Unique registrations: 11
Duplicate registrations removed: 3
```

Duplicate registrations removed:

| Removed registration | Retained registration | Learner | Course |
|---|---|---|---|
| R004 | R001 | Asha | Python |
| R008 | R005 | Kiran | Cloud |
| R014 | R009 | Sara | Data Science |

### Step 3 – Eligibility check

```text
STEP 3 - ELIGIBILITY CHECK
Eligible registrations: 9
Ineligible registrations: 2
Arun - Cloud: Missing mandatory prerequisite
Omar - Data Science: Missing mandatory prerequisite
```

### Step 4 – Waitlist promotion

Each course has two available seats.

```text
STEP 4 - WAITLIST PROMOTION
Promoted learners: 6

PROMOTED ROSTER
Python        | L103  | Meena    |  95
Cloud         | L104  | Kiran    |  92
Data Science  | L109  | Nila     |  96
Python        | L101  | Asha     |  91
Data Science  | L107  | Sara     |  90
Cloud         | L105  | Divya    |  89

REMAINING WAITLIST
Data Science  | L111  | Zoya     |  91
Data Science  | L108  | Vijay    |  93
Python        | L102  | Ravi     |  88
```

Promotion priority:
1. Higher seniority first.
2. Earlier registration time first.
3. Learner ID resolves any remaining tie.

### Step 5 – Key function sorting

```text
STEP 5 - KEY FUNCTION SORTING

SORTED ROSTER
Cloud         | L104  | Kiran    |  92
Cloud         | L105  | Divya    |  89
Data Science  | L109  | Nila     |  96
Data Science  | L107  | Sara     |  90
Python        | L103  | Meena    |  95
Python        | L101  | Asha     |  91
```

### Step 6 – total_ordering comparison

```text
STEP 6 - TOTAL_ORDERING COMPARISON
Comparator-style sorted roster:
Cloud         | L104  | Kiran    |  92
Cloud         | L105  | Divya    |  89
Data Science  | L109  | Nila     |  96
Data Science  | L107  | Sara     |  90
Python        | L103  | Meena    |  95
Python        | L101  | Asha     |  91
```

Both approaches produce the same order.

### Step 7 – Generator-based batches

```text
STEP 7 - GENERATOR-BASED BATCHES
Batch 1
Cloud         | L104  | Kiran    |  92
Cloud         | L105  | Divya    |  89
Batch 2
Data Science  | L109  | Nila     |  96
Data Science  | L107  | Sara     |  90
Batch 3
Python        | L103  | Meena    |  95
Python        | L101  | Asha     |  91
```

### Step 8 – Frozenset prerequisites

```text
STEP 8 - FROZENSET PREREQUISITES
Mandatory prerequisites: ['Mathematics', 'Programming']
Asha     | Python        | Eligible
Ravi     | Python        | Eligible
Meena    | Python        | Eligible
Kiran    | Cloud         | Eligible
Divya    | Cloud         | Eligible
Arun     | Cloud         | Not eligible
Sara     | Data Science  | Eligible
Vijay    | Data Science  | Eligible
Nila     | Data Science  | Eligible
Omar     | Data Science  | Not eligible
Zoya     | Data Science  | Eligible
```

Run the tests:

```powershell
python driver.py
```

Expected test summary:

```text
All Set 3 tests passed.
Input registrations: 14
Unique registrations: 11
Duplicates removed: 3
Eligible registrations: 9
Ineligible registrations: 2
Promoted learners: 6
Remaining waitlist: 3
Generator batches: 3
```
