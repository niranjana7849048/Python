# Customer Master De-duplication – Design Notes

## 1. Customer Equality and Hashing

The `Customer` class implements:

- `__eq__()` – compares customers using normalised email addresses.
- `__hash__()` – generates a hash using the same normalised email.
- `__repr__()` – provides a developer-oriented representation.
- `__str__()` – provides a readable customer description.

Email normalisation uses `strip()` and `casefold()` to remove surrounding whitespace and handle case differences.

### Equality and hash consistency

The key rule is:

If two objects are equal, their hash values must also be equal.

```python
first = Customer("Asha", "ASHA@example.com", "9876543210")
second = Customer("Asha", "asha@example.com", "9876543210")

print(first == second)
print(hash(first) == hash(second))
```

Both comparisons return `True`.

A set uses hashing to locate possible matches and equality to confirm duplicates. Hash collisions are possible, so hashing alone does not establish equality.

## 2. Frozen Dataclass and NamedTuple

The program compares three value-object approaches:

| Feature | Regular class | Frozen dataclass | NamedTuple |
|---|---|---|---|
| Mutability | Mutable | Immutable through normal assignment | Immutable |
| Generated equality | No | Yes | Yes |
| Generated hash | No | Yes, when fields are hashable | Yes, when fields are hashable |
| Default representation | Object representation | Field-based representation | Tuple-style representation |
| Field access | Attributes | Attributes | Attributes |
| Storage | Normal instance dictionary by default | Normal instance dictionary by default unless slots are used | Tuple-based |

The regular class uses email-based equality and hashing.

The frozen dataclass and NamedTuple use their default equality and hashing behaviour, which compares all fields. Their email values are therefore not equivalent in the example if their original casing differs.

### Memory measurement

`sys.getsizeof()` reports shallow object size, not the total memory occupied by referenced objects.

The regular class instance and its `__dict__` are measured separately. Results vary with Python version and platform.

## 3. String Handling

The program uses:

- `strip()` – removes leading and trailing whitespace.
- `split()` – separates a full name into parts.
- `casefold()` – performs case normalisation.
- `join()` – collapses repeated spaces.
- `replace()` – creates a modified string.
- `id()` – displays an object's identity.
- `sys.intern()` – interns equal strings for reuse.

### String immutability

Python strings cannot be modified in place.

For example:

```python
text = "customer"
updated = text.replace("customer", "client")
```

`updated` refers to a new string. The original `text` remains unchanged.

### String interning

`sys.intern()` returns an interned version of a string. Repeated calls for the same string can return the same object.

The identity comparison demonstrates this:

```python
first = sys.intern("crm_customer")
second = sys.intern("crm_customer")

print(first is second)
```

The expected result is `True`.

## 4. Protocols

`Notifier` is a `typing.Protocol` that defines a `send()` method.

Two unrelated classes implement the required method:

- `EmailNotifier`
- `SmsNotifier`

Neither class inherits from `Notifier`.

They can both be passed to `notify_customer()` because they satisfy the required interface. This is structural typing.

## 5. Class Method

`from_csv_line()` is a class method.

It receives `cls` and creates a Customer object from a comma-separated record.

```python
customer = Customer.from_csv_line(
    "Kiran Raj,kiran@example.com,9000012345"
)
```

This is an alternative constructor.

## 6. Static Method

Static methods do not receive `self` or `cls`.

The Customer class uses static methods for independent string operations:

- `normalise_email()`
- `clean_name()`
- `mask_phone()`
- `split_full_name()`

These methods are related to customer processing but do not require access to an individual Customer instance.

## 7. Dunder Methods

| Method | Purpose |
|---|---|
| `__eq__` | Defines equality |
| `__hash__` | Defines hash behaviour |
| `__repr__` | Developer-oriented representation |
| `__str__` | Human-readable representation |

`repr(customer)` invokes `__repr__()`, while `str(customer)` and `print(customer)` use `__str__()` when available.

## 8. Concepts Demonstrated

- Protocols
- Class methods
- Static methods
- Dataclasses
- NamedTuple
- String API
- String immutability
- String interning
- `id()`
- `__eq__`
- `__hash__`
- `__repr__`
- `__str__`
- Set-based duplicate removal
