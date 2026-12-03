
from datetime import datetime
from itertools import groupby

from main import (
    LOG_FILE,
    SAMPLE_LINES,
    average_response_time,
    count_errors_per_hour,
    create_sample_log,
    first_ten_errors,
    get_errors,
    group_errors_by_service,
    maximum_response_time,
    parse_log_line,
    read_logs
)


def load_test_records():
    malformed = []
    records = list(read_logs(LOG_FILE, malformed))
    return records, malformed


def test_log_file_creation():
    create_sample_log()

    assert LOG_FILE.exists()
    assert len(SAMPLE_LINES) == 20

    print("Sample log creation test passed")


def test_generator_processing():
    malformed = []
    records = list(read_logs(LOG_FILE, malformed))

    assert len(records) == 18
    assert len(malformed) == 2

    print("Lazy generator and malformed-line tests passed")


def test_log_parser():
    record = parse_log_line(
        "2026-12-01 09:00:10|ERROR|API|450|Request failed"
    )

    assert record["level"] == "ERROR"
    assert record["service"] == "API"
    assert record["response_time"] == 450

    print("Log parsing test passed")


def test_hourly_error_counts():
    records, _ = load_test_records()
    errors = get_errors(records)

    counts = count_errors_per_hour(errors)

    assert counts == {
        "2026-12-01 09:00": 2,
        "2026-12-01 10:00": 3,
        "2026-12-01 11:00": 3,
        "2026-12-01 12:00": 3,
        "2026-12-01 13:00": 1
    }

    print("Hourly error grouping test passed")


def test_first_ten_errors():
    records, _ = load_test_records()
    errors = get_errors(records)

    first_ten = first_ten_errors(errors)

    assert len(first_ten) == 10
    assert all(record["level"] == "ERROR" for record in first_ten)

    print("Chain and islice test passed")


def test_service_grouping():
    records, _ = load_test_records()
    errors = get_errors(records)

    grouped = group_errors_by_service(errors)

    assert len(grouped["API"]) == 5
    assert len(grouped["DATABASE"]) == 3
    assert len(grouped["AUTH"]) == 4

    print("Defaultdict service grouping test passed")


def test_average_response_time():
    records, _ = load_test_records()

    averages = average_response_time(records)

    assert set(averages) == {"API", "AUTH", "DATABASE"}

    assert round(averages["API"], 2) == 580.0
    assert round(averages["AUTH"], 2) == 380.0
    assert round(averages["DATABASE"], 2) == 640.0

    print("Average response time test passed")


def test_maximum_response_time():
    records, _ = load_test_records()

    result = maximum_response_time(records)

    expected = max(
        record["response_time"] for record in records
    )

    assert result == expected == 1000

    print("Reduce and max comparison test passed")


def run_tests():
    print("RUNNING SERVER LOG ANALYTICS TESTS\n")

    test_log_file_creation()
    test_generator_processing()
    test_log_parser()
    test_hourly_error_counts()
    test_first_ten_errors()
    test_service_grouping()
    test_average_response_time()
    test_maximum_response_time()

    print("\nAll tests passed")


if __name__ == "__main__":
    run_tests()
