
# Set 2 – Design Notes

## 1. Dictionary for inventory

The inventory uses a dictionary with SKU as its key:

```python
inventory = {
    "P101": product
}
```

This supports direct product lookup using SKU.

Operations:
- Add: insert a product using its SKU.
- Update: change the stock quantity.
- Remove: delete the product using its SKU.
- Low-stock listing: filter products whose stock is at or below the configured threshold.

## 2. Sorting and total_ordering

Products are sorted using a tuple key:

```python
(
    product.category.casefold(),
    -product.stock,
    product.name.casefold(),
    product.sku
)
```

The sorting order is:
1. Category ascending.
2. Stock quantity descending.
3. Product name ascending.
4. SKU ascending as a final tie-breaker.

`functools.total_ordering` reduces the number of comparison methods that must be implemented.

The Product class defines:
- `__eq__()` for equality.
- `__lt__()` for less-than comparison.

Python derives the other comparison operations.

## 3. Deque for recent activity

A deque is used with:

```python
deque(maxlen=10)
```

It stores only the latest ten stock movements. When a new activity is appended after the deque is full, the oldest entry is automatically discarded.

## 4. Generic Repository

The repository uses `TypeVar`, `Generic`, and `Callable`.

```python
T = TypeVar("T")

class Repository(Generic[T]):
    ...
```

The same repository implementation can store different object types.

Examples:
- `Repository[Product]`
- `Repository[Supplier]`

The key getter determines how each object's unique key is obtained.

## 5. Integer caching, is and ==

- `==` compares values.
- `is` checks whether two references point to the same object.

Some Python implementations, including CPython, cache commonly used small integers. This can cause two references to small integer values to point to the same object.

Integer caching is an implementation detail. Code should use `==` for numeric value comparisons, not `is`.

## Collection choices

| Requirement | Collection or feature | Reason |
|---|---|---|
| Inventory storage | `dict` | SKU-based lookup |
| Product ordering | `sorted()` with tuple key | Multiple sorting criteria |
| Comparison methods | `total_ordering` | Derives comparison operations |
| Recent activity | `deque(maxlen=10)` | Maintains a fixed-size log |
| Generic data storage | `Generic`, `TypeVar` | Reusable repository |
| Integer identity | `is` and `==` | Demonstrates identity versus equality |

## Complexity

| Operation | Typical time complexity |
|---|---:|
| Dictionary lookup | O(1) average |
| Add product | O(1) average |
| Update stock | O(1) average |
| Remove product | O(1) average |
| Low-stock listing | O(n) |
| Sorting products | O(n log n) |
| Append to deque | O(1) |
| Repository lookup | O(1) average |

Here, `n` represents the number of products.
