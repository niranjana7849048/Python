
# Design Notes – Set 3
## Invoice Due-Date and Time-Zone Calculator

### 1. Date and Time Calculations

The `datetime` module is used for date and time operations.

- `date` represents a calendar date.
- `datetime` represents both date and time.
- `timedelta` represents a duration.
- Adding `timedelta(days=30)` calculates the invoice due date.
- Subtracting dates calculates the number of overdue days.

The due date is calculated as:

    due_date = invoice_date + timedelta(days=30)

An invoice is considered overdue only when the current date is later than its due date.

### 2. Time-Zone Conversion

The `zoneinfo` module provides IANA time-zone support.

The program converts UTC timestamps into:

- UTC
- Asia/Kolkata
- America/New_York

The conversion uses `astimezone()`.

A timezone-aware datetime contains timezone information and can represent a specific moment in time.

A naive datetime does not contain timezone information. Its actual timezone cannot be determined reliably.

The program rejects naive timestamps instead of assuming they represent UTC.

### 3. Daylight-Saving Time

Some regions change their UTC offset during the year.

America/New_York observes daylight-saving time.

The tests check the transition on March 8, 2026:

- Before the transition, the UTC offset is -05:00.
- After the transition, the UTC offset is -04:00.

The `zoneinfo` module handles this conversion automatically.

### 4. Next Working Day

The `next_working_day()` function skips:

- Saturday
- Sunday
- Dates included in the holiday set

The function starts checking from the day after the supplied date.

For example, when Friday, December 4, 2026 is supplied, the next working day is Tuesday, December 8, because the weekend and Monday's holiday are skipped.

### 5. None-Handling

The `find_invoice_by_id()` function returns:

- An `Invoice` object when the invoice exists.
- `None` when the invoice does not exist.

Its return type is:

    Invoice | None

The `display_invoice()` function uses a guard clause to handle missing invoices before accessing their attributes.

This avoids errors caused by attempting to access properties on `None`.

### 6. Sorting Overdue Invoices

The `get_overdue_invoices()` function uses:

- A list comprehension to select overdue invoices.
- `sorted()` to arrange the selected invoices.
- A lambda expression as the sorting key.

The sorting priority is:

1. Highest overdue days first.
2. Highest invoice amount first when overdue days are equal.

The key is:

    key=lambda invoice: (
        -invoice.overdue_days(as_of_date),
        -invoice.amount
    )

Negative values provide descending order.

### 7. Test Cases

The driver verifies:

| Test | Expected behavior |
|---|---|
| Due date itself | 0 overdue days |
| One day after due date | 1 overdue day |
| Two days after due date | 2 overdue days |
| Before due date | 0 overdue days |
| UTC to Kolkata | Correct +05:30 offset |
| UTC to New York | Correct seasonal offset |
| DST transition | Correct offset change |
| Naive datetime | Rejected |
| Friday before weekend | Skips weekend |
| Weekend before holiday | Skips weekend and holiday |
| Missing invoice | Returns None |
| Overdue sorting | Descending overdue days and amount |

### 8. Windows Environment Note

Python 3.9 and later include `zoneinfo` in the standard library.

On Windows, the IANA time-zone database may not be installed by default. If a `ZoneInfoNotFoundError` occurs, install the timezone database:

    python -m pip install tzdata

No additional package is needed when the system already provides the required timezone database.
