
# Set 1 – Design Notes

## 1. Duplicate removal using a set

A set stores unique values. Each ticket is identified for duplicate checking by:

```python
(ticket.user.casefold(), ticket.summary.casefold())
```

Tickets are sorted by creation time before checking the set. Therefore, the earliest ticket is retained.

## 2. Sorting collections

The `sorted()` function accepts a `key` function to define sorting behaviour.

The ticket sort uses:

```python
key=lambda ticket: (
    -ticket.priority,
    ticket.created_at,
    ticket.ticket_no
)
```

The negative priority sorts higher-priority tickets first.

`operator.attrgetter()` retrieves object attributes for sorting. It is used to sort by creation time and ticket number.

## 3. Priority queue using heapq

`heapq` implements a min-heap. A smaller value is served first.

Using negative priority converts higher ticket priorities into smaller heap values.

The heap tuple also includes creation time and ticket number. These fields resolve priority ties consistently and prevent Python from needing to compare Ticket objects.

## 4. Counter and defaultdict

- `Counter` counts tickets belonging to each category.
- `defaultdict(list)` groups ticket numbers by user without requiring manual list initialization.

## 5. Custom iterator protocol

`UnresolvedTicketIterator` implements:

- `__iter__()` – returns the iterator itself.
- `__next__()` – returns the next unresolved ticket.
- `StopIteration` – signals that no more unresolved tickets are available.

## Collection choices

| Requirement | Collection or tool | Reason |
|---|---|---|
| Duplicate detection | `set` | Fast membership checking |
| Ticket sorting | `sorted()` | Custom ordering |
| Attribute-based sorting | `attrgetter` | Retrieves object attributes |
| Priority queue | `heapq` | Efficient priority-based retrieval |
| Category statistics | `Counter` | Frequency counting |
| User grouping | `defaultdict(list)` | Automatic list creation |
| Unresolved ticket traversal | Custom iterator | Controls which tickets are yielded |

## Complexity

| Operation | Typical time complexity |
|---|---:|
| Duplicate removal | O(n log n) including initial sorting |
| Ticket sorting | O(n log n) |
| Heap insertion | O(log n) per ticket |
| Heap removal | O(log n) per ticket |
| Category counting | O(n) |
| User grouping | O(n) |
| Iterator traversal | O(n) |

Here, `n` represents the number of tickets.
