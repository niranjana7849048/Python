
# Set 3 – Design Notes

## 1. Waitlist using heapq

The waitlist uses a heap to determine promotion order.

Each heap entry contains:

```python
(
    -seniority,
    registered_at,
    learner_id,
    registration_id,
    registration
)
```

The ordering rules are:

1. Higher seniority first.
2. Earlier registration time first.
3. Learner ID and registration ID resolve ties.

Negative seniority is used because `heapq` is a min-heap.

Each course has its own seat limit. Eligible learners are promoted until the available seats are filled. Other eligible learners remain on the waitlist.

## 2. Duplicate removal using a set

A registration is considered a duplicate when the same learner registers for the same course more than once.

The duplicate key is:

```python
(course.casefold(), learner_id.casefold())
```

Registrations are sorted by registration time before duplicate detection. This ensures that the earliest registration is retained.

## 3. Sorting the final roster

The final roster uses a key function:

```python
(
    registration.course.casefold(),
    -registration.score,
    registration.name.casefold(),
    registration.learner_id
)
```

Sorting order:

1. Course ascending.
2. Score descending.
3. Learner name ascending.
4. Learner ID ascending.

### Comparison using total_ordering

Python does not have a direct Java-style `Comparator` interface. Rich comparison methods provide a comparable approach.

`ComparableRosterEntry` implements:

- `__eq__()` for equality.
- `__lt__()` for less-than comparison.

The `@total_ordering` decorator derives the remaining comparison operations.

The class uses the same sorting key as the key-function approach, allowing both methods to produce the same order.

## 4. Generator-based iterator

The `learner_batches()` function uses `yield` to return learners in batches.

```python
def learner_batches(roster, batch_size=2):
    for start in range(0, len(roster), batch_size):
        yield roster[start:start + batch_size]
```

A generator is lazy: it produces each batch only when requested instead of constructing all batches in advance.

## 5. Frozenset and eligibility

Mandatory prerequisites are stored in a `frozenset`:

```python
MANDATORY_PREREQUISITES = frozenset({
    "Programming",
    "Mathematics",
})
```

A frozenset is immutable after creation.

The `issubset()` method checks whether all mandatory prerequisites are present in a learner's completed courses.

Set difference identifies missing prerequisites:

```python
missing = MANDATORY_PREREQUISITES - completed_courses
```

An empty result means the learner is eligible.

## Collection choices

| Requirement | Collection or feature | Reason |
|---|---|---|
| Waitlist priority | `heapq` | Priority-based promotion |
| Duplicate detection | `set` | Unique registration keys |
| Final roster sorting | `sorted()` and tuple key | Multiple sorting conditions |
| Comparable objects | `total_ordering` | Rich comparison support |
| Lazy batch processing | Generator with `yield` | Produces batches on demand |
| Mandatory prerequisites | `frozenset` | Immutable collection |
| Eligibility checking | Set operations | Checks required courses |

## Complexity

Let `n` represent the number of registrations.

| Operation | Typical time complexity |
|---|---:|
| Duplicate removal, including sorting | O(n log n) |
| Heap insertion | O(log n) per registration |
| Heap removal | O(log n) per registration |
| Complete heap processing | O(n log n) |
| Final roster sorting | O(r log r) |
| Prerequisite subset checking | O(p) |
| Generator batch traversal | O(r) overall |

Here, `r` is the number of promoted learners and `p` is the number of mandatory prerequisites.
