
# Set 1 – Design Notes

## 1. Callable validation rules

A callable is any object that can be called like a function.

Each validation rule is implemented as an independent function accepting an `Order` object and returning a Boolean.

| Validation rule | Condition |
|---|---|
| Amount | Amount must be greater than zero |
| Pincode | Must contain exactly six digits |
| Stock | Stock must be available |
| Coupon | Expiry date must not be earlier than today |
| Payment | Payment mode must be in the allowed set |

Keeping the rules independent makes them reusable.

## 2. Combining rules

Three helper functions combine validation callables.

- `and_()` returns True only when every rule passes.
- `or_()` returns True when at least one rule passes.
- `negate()` reverses the result of a rule.

The `all()` and `any()` functions evaluate the rules.

The `filter()` function selects orders that pass all five validation rules.

## 3. map() and reduce()

### map()

`map()` applies a function to every item in an iterable.

In this program, it calculates the payable amount for every valid order, including its state-specific tax.

### reduce()

`functools.reduce()` combines iterable elements into one result.

It is used to:
- Calculate the total payable amount.
- Find the order with the highest base amount.

## 4. functools.partial

`partial()` creates a new callable by fixing some arguments of an existing function.

The same `calculate_tax()` function is configured with different tax rates for Tamil Nadu, Maharashtra and Karnataka.

| State | Example tax rate |
|---|---:|
| Tamil Nadu | 5% |
| Maharashtra | 8% |
| Karnataka | 10% |

These rates are illustrative values for the assignment, not official tax guidance.

## 5. None handling

### Before: Silent None handling

```python
def find_order_by_id(orders, order_id):
    for order in orders:
        if order.order_id == order_id:
            return order

    return None
```

The function can return an order or `None`. A caller that assumes an order always exists may encounter an error when accessing its attributes.

### After: Explicit return type and guard clause

```python
def find_order_by_id(
    orders: list[Order], order_id: str
) -> Order | None:
    for order in orders:
        if order.order_id == order_id:
            return order

    return None
```

Consume the result using the walrus operator:

```python
if order := find_order_by_id(orders, "O1008"):
    print(order)
else:
    print("Order not found")
```

The guard ensures that the order is checked before its attributes are accessed.

## Collection and feature choices

| Requirement | Feature | Purpose |
|---|---|---|
| Reusable validation | Callable functions | Independent business rules |
| Rule combination | `and_`, `or_`, `negate` | Compose validation logic |
| Select valid orders | `filter()` | Filter orders |
| Calculate payable values | `map()` | Transform order values |
| Total and maximum | `reduce()` | Aggregate values |
| State-specific tax | `partial()` | Preconfigure function arguments |
| Safe lookup | `Order | None` | Represent missing results |
| Safe result consumption | Walrus operator | Assign and test in one expression |

## Complexity

Let `n` be the number of orders.

| Operation | Typical time complexity |
|---|---:|
| One validation pass | O(1) per order |
| Filter all orders | O(n) |
| Map payable values | O(n) |
| Reduce total | O(n) |
| Reduce highest order | O(n) |
| Find order by ID | O(n) |

## Execution requirements

- Python 3.10 or later for `Order | None` syntax.
- No external packages are required.
- The example uses a fixed date (`2026-12-03`) so that test results remain reproducible.
