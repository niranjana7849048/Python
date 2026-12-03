
# Design Notes – Set 2
## Server Log Analytics

### 1. Business Requirement

The operations team needs to analyse application logs to identify error trends, service failures and response-time patterns.

The program processes log records and generates:

- Error counts per hour.
- The first ten errors.
- Error counts grouped by service.
- Average response time per service.
- Maximum response time.

Malformed records are reported and skipped without stopping the pipeline.

### 2. Generator-Based Log Reading

The `read_logs()` function uses `yield` to process log records lazily.

Instead of loading every line into memory at once, it reads one line at a time.

The parser is called inside a try/except block.

Malformed lines are recorded in a separate list and skipped.

This allows the remaining valid records to continue through the pipeline.

### 3. itertools Usage

#### groupby()

`itertools.groupby()` groups consecutive records with the same key.

The records must be sorted by the grouping key first.

The program sorts error records by their hour before grouping them.

#### chain()

`chain()` combines multiple iterables into one sequence.

The program combines API errors and errors from other services.

#### islice()

`islice()` retrieves only the first ten records from the combined iterable.

It avoids creating an unnecessary full intermediate list.

### 4. defaultdict(list)

The program groups errors by service.

Example:

    grouped = defaultdict(list)

Each service becomes a dictionary key, and its errors are stored in a list.

This avoids manually checking whether a key already exists.

### 5. Dictionary Comprehension

Average response time is calculated for each service.

The calculation uses:

    average = sum(response_times) / len(response_times)

A dictionary comprehension creates the final service-to-average mapping.

### 6. reduce() versus max()

The program calculates the maximum response time in two ways.

Using reduce():

    reduce(
        lambda maximum, record: max(
            maximum, record["response_time"]
        ),
        records,
        0
    )

Using max():

    max(
        record["response_time"]
        for record in records
    )

Both approaches produce the same result.

`max()` is simpler and more readable for this specific task.

`reduce()` demonstrates how an accumulator can process a collection.

### 7. Comprehension versus Explicit Loop

The program compares both approaches using 100,000 input lines.

Comprehension:

    values = [
        int(line.split("=")[1])
        for line in lines
    ]

Explicit loop:

    values = []

    for line in lines:
        values.append(int(line.split("=")[1]))

Both approaches create the same list.

The benchmark measures peak memory using `tracemalloc`.

For this example, both approaches retain all 100,000 results, so their memory usage is broadly comparable.

A generator expression would use less memory when results can be consumed one at a time without retaining the entire collection.

An explicit loop is preferable when processing requires multiple operations, complex branching, detailed error handling or intermediate debugging.

### 8. Expected Analysis

| Metric | Result |
|---|---:|
| Total input lines | 20 |
| Valid records | 18 |
| Malformed records | 2 |
| Error records | 12 |
| API errors | 6 |
| AUTH errors | 3 |
| DATABASE errors | 3 |
| Maximum response time | 1000 ms |

### 9. Conclusion

Generator-based processing allows large log files to be read efficiently.

`itertools` supports grouping and combining records without unnecessary intermediate collections.

`defaultdict` simplifies service grouping, while dictionary comprehensions make aggregate calculations concise.

The implementation continues processing after malformed lines and produces consistent analytics from the valid records.
