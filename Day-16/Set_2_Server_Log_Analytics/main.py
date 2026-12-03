
import csv
import tracemalloc
from collections import defaultdict
from datetime import datetime
from functools import reduce
from itertools import chain, groupby, islice
from pathlib import Path


BASE_DIR = Path(__file__).parent
LOG_FILE = BASE_DIR / "sample.log"


SAMPLE_LINES = [
    "2026-12-01 09:00:10|ERROR|API|450|Payment request failed",
    "2026-12-01 09:05:20|INFO|AUTH|120|User login successful",
    "2026-12-01 09:10:15|ERROR|DATABASE|820|Connection timeout",
    "2026-12-01 09:15:30|WARNING|API|300|High response time",
    "2026-12-01 10:00:10|ERROR|API|650|Invalid request",
    "2026-12-01 10:05:20|ERROR|AUTH|500|Token validation failed",
    "MALFORMED LOG ENTRY",
    "2026-12-01 10:15:30|INFO|DATABASE|200|Query completed",
    "2026-12-01 10:20:45|ERROR|DATABASE|900|Database unavailable",
    "2026-12-01 11:00:10|INFO|API|150|Request completed",
    "2026-12-01 11:05:20|ERROR|AUTH|700|Authentication failed",
    "2026-12-01 11:10:30|ERROR|API|550|Service unavailable",
    "2026-12-01 11:15:40|WARNING|DATABASE|400|Slow query",
    "2026-12-01 12:00:10|ERROR|DATABASE|1000|Query execution failed",
    "2026-12-01 12:05:20|INFO|AUTH|100|Session created",
    "2026-12-01 12:10:30|ERROR|API|750|Gateway timeout",
    "2026-12-01 12:15:40|ERROR|AUTH|600|Access denied",
    "INVALID|ERROR|API|not-a-number|Invalid response time",
    "2026-12-01 13:00:10|INFO|DATABASE|180|Database healthy",
    "2026-12-01 13:05:20|ERROR|API|850|Internal server error"
]


def create_sample_log():
    with open(LOG_FILE, "w", encoding="utf-8") as file:
        file.write("\n".join(SAMPLE_LINES) + "\n")


def parse_log_line(line):
    parts = line.strip().split("|", 4)

    if len(parts) != 5:
        raise ValueError("Incorrect number of log fields")

    timestamp_text, level, service, response_text, message = parts

    timestamp = datetime.strptime(
        timestamp_text,
        "%Y-%m-%d %H:%M:%S"
    )

    response_time = float(response_text)

    if response_time < 0:
        raise ValueError("Response time cannot be negative")

    if level not in {"INFO", "WARNING", "ERROR"}:
        raise ValueError(f"Invalid log level: {level}")

    if not service.strip():
        raise ValueError("Service name cannot be empty")

    return {
        "timestamp": timestamp,
        "level": level,
        "service": service,
        "response_time": response_time,
        "message": message
    }


def read_logs(file_path, malformed_lines):
    with open(file_path, "r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            try:
                yield parse_log_line(line)
            except (ValueError, TypeError) as error:
                malformed_lines.append((line_number, str(error)))


def get_errors(records):
    return [
        record for record in records
        if record["level"] == "ERROR"
    ]


def count_errors_per_hour(errors):
    sorted_errors = sorted(
        errors,
        key=lambda record: record["timestamp"].replace(
            minute=0, second=0, microsecond=0
        )
    )

    grouped = groupby(
        sorted_errors,
        key=lambda record: record["timestamp"].strftime("%Y-%m-%d %H:00")
    )

    return {
        hour: sum(1 for _ in group)
        for hour, group in grouped
    }


def first_ten_errors(errors):
    api_errors = (
        record for record in errors
        if record["service"] == "API"
    )

    other_errors = (
        record for record in errors
        if record["service"] != "API"
    )

    return list(islice(chain(api_errors, other_errors), 10))


def group_errors_by_service(errors):
    grouped = defaultdict(list)

    for error in errors:
        grouped[error["service"]].append(error)

    return grouped


def average_response_time(records):
    response_times = defaultdict(list)

    for record in records:
        response_times[record["service"]].append(
            record["response_time"]
        )

    return {
        service: sum(times) / len(times)
        for service, times in response_times.items()
    }


def maximum_response_time(records):
    if not records:
        return 0

    return reduce(
        lambda maximum, record: max(
            maximum, record["response_time"]
        ),
        records,
        0
    )


def benchmark_comprehension_and_loop():
    lines = [
        f"response={index % 1000}"
        for index in range(100000)
    ]

    def measure_comprehension():
        tracemalloc.start()

        values = [
            int(line.split("=")[1])
            for line in lines
        ]

        _, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        return values, peak

    def measure_loop():
        tracemalloc.start()

        values = []

        for line in lines:
            values.append(int(line.split("=")[1]))

        _, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        return values, peak

    comprehension_values, comprehension_memory = (
        measure_comprehension()
    )

    loop_values, loop_memory = measure_loop()

    assert comprehension_values == loop_values

    print("\n100,000-LINE PROCESSING COMPARISON")
    print(
        "Comprehension peak memory:",
        f"{comprehension_memory / 1024:.2f} KB"
    )
    print(
        "Explicit loop peak memory:",
        f"{loop_memory / 1024:.2f} KB"
    )
    print("Both approaches produced identical results")


def analyse_logs():
    malformed_lines = []

    records = list(
        read_logs(LOG_FILE, malformed_lines)
    )

    errors = get_errors(records)

    print("SERVER LOG ANALYTICS")
    print(f"Total input lines: {len(SAMPLE_LINES)}")
    print(f"Valid records: {len(records)}")
    print(f"Malformed records: {len(malformed_lines)}")
    print(f"Error records: {len(errors)}")

    print("\nMALFORMED LINE REPORT")

    for line_number, reason in malformed_lines:
        print(f"Line {line_number}: {reason}")

    print("\nERROR COUNTS PER HOUR")

    hourly_counts = count_errors_per_hour(errors)

    for hour, count in hourly_counts.items():
        print(f"{hour}: {count}")

    print("\nFIRST 10 ERRORS")

    for record in first_ten_errors(errors):
        print(
            f"{record['timestamp']} | "
            f"{record['service']} | "
            f"{record['message']}"
        )

    print("\nERRORS GROUPED BY SERVICE")

    grouped = group_errors_by_service(errors)

    for service, service_errors in sorted(grouped.items()):
        print(f"{service}: {len(service_errors)} errors")

    print("\nAVERAGE RESPONSE TIME PER SERVICE")

    averages = average_response_time(records)

    for service, average in sorted(averages.items()):
        print(f"{service}: {average:.2f} ms")

    reduced_maximum = maximum_response_time(records)

    builtin_maximum = max(
        record["response_time"] for record in records
    )

    print("\nMAXIMUM RESPONSE TIME")
    print(f"Using reduce(): {reduced_maximum:.2f} ms")
    print(f"Using max(): {builtin_maximum:.2f} ms")

    assert reduced_maximum == builtin_maximum

    benchmark_comprehension_and_loop()


def main():
    create_sample_log()
    analyse_logs()


if __name__ == "__main__":
    main()
