
# Set 2 – Design Notes

## 1. Callable class – `DiscountRule`

A callable object behaves like a function when its class defines `__call__()`.

```python
class DiscountRule:
    def __init__(self, name, percentage):
        self.name = name
        self.percentage = percentage

    def __call__(self, amount):
        return amount * (1 - self.percentage / 100)
```

Each discount rule is configured with a name and percentage.

Three instances are created:
- Early-bird: 10%
- Sibling: 5%
- Scholarship: 20%

## 2. Chaining discounts with reduce()

`functools.reduce()` applies each discount to the result of the previous discount.

For an initial fee of Rs.100,000:

| Stage | Calculation | Remaining fee |
|---|---|---:|
| Initial | — | Rs.100,000 |
| Early-bird | 10% discount | Rs.90,000 |
| Sibling | 5% discount | Rs.85,500 |
| Scholarship | 20% discount | Rs.68,400 |

The intermediate values verify the configured application order.

**Important:** These are sequential percentage discounts. Reversing their order produces the same final amount because multiplying by the percentage factors is commutative. The intermediate amounts, however, differ.

## 3. Procedural versus functional programming

### Procedural approach

The original function uses:
- A loop to process students.
- `if` statements to check discount eligibility.
- Repeated fee calculations.
- A list to store results.

### Functional-style refactoring

The refactored function uses:
- A list comprehension to produce results.
- A separate function to select applicable discount rules.
- `reduce()` to apply the rules.
- Callable objects to represent discount operations.

Both implementations produce the same results for the supplied students.

## 4. Bound methods and constructor references

A bound method is a method attached to a particular object. It already has access to that object's instance.

A constructor reference allows a class or class method to be passed as a callable.

Examples:
- `Student.from_dict` is used as a constructor reference with `map()`.
- `student.get_fee` is a bound method.
- `student.display_name` is a bound method.

To demonstrate bound methods as values passed to `map()`, use:

```python
fee_methods = [student.get_fee for student in students]
fees = list(map(lambda method: method(), fee_methods))
```

To use bound methods in a dictionary dispatch table:

```python
dispatch_table = {
    "name": students[0].display_name,
    "fee": students[0].get_fee,
}

print(dispatch_table["name"]())
print(dispatch_table["fee"]())
```

For sorting multiple students, use a key function that calls each student's method:

```python
sorted_students = sorted(
    students,
    key=lambda student: student.sort_key()
)
```

## 5. Closure late-binding problem

A closure is a function that remembers variables from its enclosing scope.

When lambdas are created inside a loop, they capture the variable, not its value at the time the lambda was created.

Example:

```python
percentages = [10, 20, 30]

incorrect_rules = [
    lambda amount: amount * (1 - percentage / 100)
    for percentage in percentages
]
```

All three lambdas use the final value of `percentage`, which is 30.

Therefore, the results for Rs.1,000 are:

```text
[700.0, 700.0, 700.0]
```

### Fix using a default argument

```python
correct_rules = [
    lambda amount, percentage=percentage:
        amount * (1 - percentage / 100)
    for percentage in percentages
]
```

Each lambda captures its own percentage value.

Results:

```text
[900.0, 800.0, 700.0]
```

## Feature selection

| Requirement | Feature | Purpose |
|---|---|---|
| Reusable discounts | Callable class | Objects behave like functions |
| Sequential discounts | `reduce()` | Apply operations successively |
| Refactoring | Lambda and comprehensions | Functional-style processing |
| Sorting | `sorted()` | Order students |
| Transforming data | `map()` | Apply callables to items |
| Constructor reference | `Student.from_dict` | Create objects from dictionaries |
| Dynamic operation selection | Dictionary dispatch | Select operations by key |
| Closure correction | Default arguments | Capture loop values |

## Execution requirements

- Python 3.10 or later.
- No external packages required.
