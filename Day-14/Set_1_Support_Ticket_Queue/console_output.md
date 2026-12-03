### Step 1 – Duplicate removal

```text
Original ticket count: 30
After duplicate removal: 25
Duplicates removed: 5
```

The earliest ticket is retained for each matching user and summary.

Duplicate tickets removed:

| Removed ticket | Retained ticket |
|---|---|
| T003 | T001 |
| T008 | T002 |
| T015 | T005 |
| T024 | T010 |
| T029 | T020 |

### Step 2 – Sorting

Tickets are sorted by:
1. Priority in descending order.
2. Creation time in ascending order.
3. Ticket number in ascending order.

The highest-priority tickets appear first.

### Step 3 – Priority queue

The heap serves tickets using this priority:

```text
(-priority, created_at, ticket_no)
```

This makes higher-priority tickets appear first. Creation time and ticket number resolve ties.

### Step 4 – Statistics

Category and user counts are generated from the 25 unique tickets using `Counter` and `defaultdict`.

### Step 5 – Unresolved tickets

The custom iterator returns only tickets whose `resolved` value is `False`.

Run the tests:

```powershell
python driver.py
```

Expected test summary:

```text
All Set 1 tests passed.
Input tickets: 30
Unique tickets: 25
Duplicates removed: 5
Unresolved tickets: 19
```
