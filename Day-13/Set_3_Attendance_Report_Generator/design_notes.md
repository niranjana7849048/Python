# Attendance Report Generator – Design Notes

## 1. Learner and Course Equality

Both `Learner` and `Course` implement:

- `__eq__()` to compare objects using their unique IDs.
- `__hash__()` to allow objects to be used as dictionary keys.
- `__repr__()` to provide a developer-readable representation.
- `__str__()` to provide a readable description.

For Learner:

```python
def __eq__(self, other):
    if not isinstance(other, Learner):
        return NotImplemented

    return self.learner_id == other.learner_id
```

For Course, equality is based on `course_id`.

## 2. Dictionary Keys

Objects can be used as dictionary keys when they are hashable.

The program uses Learner and Course objects as dictionary keys.

Two learners with the same learner ID are treated as equal, even if their names differ.

When an equal key is inserted into a dictionary, the existing value is replaced.

## 3. Attendance Report Formatting

The report uses Python string methods:

| Method | Purpose |
|---|---|
| `center()` | Centres the report title |
| `ljust()` | Left-aligns learner ID and name |
| `rjust()` | Right-aligns numeric values |
| `format()` | Formats the attendance percentage |

Attendance percentage:

\[
\text{Attendance Percentage}
=
\frac{\text{Present Days}}{\text{Total Days}}
\times 100
\]

Example:

```python
"{:>10.2f}%".format(90.0)
```

This formats the percentage to two decimal places and right-aligns it.

## 4. Parsing and Validating Attendance Lines

The expected input format is:

```text
L101|Asha|2024-03-01|P
```

The parser uses:

- `strip()` to remove surrounding whitespace.
- `split("|")` to separate fields.
- `isdigit()` to validate the numeric portion of the learner ID.
- `date.fromisoformat()` to validate the date.
- Status validation to accept only `P` or `A`.

Malformed records are reported with their line number and reason. Valid records are stored as `AttendanceRecord` objects.

## 5. Immutable AttendanceRecord

The program uses:

```python
@dataclass(frozen=True)
class AttendanceRecord:
    learner_id: str
    learner_name: str
    attendance_date: date
    status: str
```

The `frozen=True` option prevents normal attribute reassignment after construction.

For example:

```python
record.status = "A"
```

Raises `AttributeError`.

This provides immutable record objects for attendance data.

## 6. Static Method

`is_valid_learner_id()` is a static method.

It checks whether the ID:

- Starts with `L`.
- Contains exactly four characters.
- Has three digits after the letter.

It does not need an instance of Learner.

## 7. Class Method

`from_dict()` is a class method.

It creates a Learner from dictionary data:

```python
learner = Learner.from_dict({
    "learner_id": "L105",
    "name": "Arun Kumar"
})
```

It uses `cls` to construct the object.

## 8. String Immutability

Python strings are immutable. Their contents cannot be modified in place.

String methods such as `strip()`, `split()`, and `replace()` return new values rather than changing the original string.

For example:

```python
name = "  Asha  "
cleaned = name.strip()
```

The original `name` remains unchanged.

## 9. Dunder Methods

| Method | Purpose |
|---|---|
| `__eq__` | Defines equality between objects |
| `__hash__` | Makes objects usable as hash-based keys |
| `__repr__` | Developer-oriented representation |
| `__str__` | Human-readable representation |

Equality and hashing must be consistent: if two objects compare equal, they must have the same hash.

## 10. Concepts Demonstrated

- Classes and objects
- Equality and hashing
- Dictionary keys
- String formatting
- String API
- String parsing and validation
- Dataclasses
- Frozen dataclasses
- Static methods
- Class methods
- Dunder methods
- String immutability
