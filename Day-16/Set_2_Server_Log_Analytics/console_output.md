SERVER LOG ANALYTICS

Total input lines: 20
Valid records: 18
Malformed records: 2
Error records: 12

MALFORMED LINE REPORT

Line 7: Incorrect number of log fields
Line 18: time data 'INVALID' does not match format '%Y-%m-%d %H:%M:%S'

ERROR COUNTS PER HOUR

2026-12-01 09:00: 2
2026-12-01 10:00: 3
2026-12-01 11:00: 3
2026-12-01 12:00: 3
2026-12-01 13:00: 1

FIRST 10 ERRORS

2026-12-01 09:00:10 | API | Payment request failed
2026-12-01 09:15:30 | API | High response time
2026-12-01 10:00:10 | API | Invalid request
2026-12-01 11:10:30 | API | Service unavailable
2026-12-01 12:10:30 | API | Gateway timeout
2026-12-01 13:05:20 | API | Internal server error
2026-12-01 09:10:15 | DATABASE | Connection timeout
2026-12-01 10:20:45 | DATABASE | Database unavailable
2026-12-01 12:00:10 | DATABASE | Query execution failed
2026-12-01 10:05:20 | AUTH | Token validation failed

ERRORS GROUPED BY SERVICE

API: 6 errors
AUTH: 3 errors
DATABASE: 3 errors

AVERAGE RESPONSE TIME PER SERVICE

API: 528.57 ms
AUTH: 380.00 ms
DATABASE: 600.00 ms

MAXIMUM RESPONSE TIME

Using reduce(): 1000.00 ms
Using max(): 1000.00 ms

100,000-LINE PROCESSING COMPARISON

Comprehension peak memory: Runtime-dependent
Explicit loop peak memory: Runtime-dependent
Both approaches produced identical results


## driver.py

RUNNING SERVER LOG ANALYTICS TESTS

Sample log creation test passed
Lazy generator and malformed-line tests passed
Log parsing test passed
Hourly error grouping test passed
Chain and islice test passed
Defaultdict service grouping test passed
Average response time test passed
Reduce and max comparison test passed

All tests passed
