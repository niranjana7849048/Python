
import csv
import tempfile
from pathlib import Path

from main import (
    InvalidAmountError,
    PaymentError,
    ReconciliationError,
    ValidationError,
    audit_logger,
    create_sample_csv,
    process_payments,
    validate_payment
)


def test_input_file():
    create_sample_csv()

    with open(
        Path(__file__).parent / "payments.csv",
        "r",
        newline="",
        encoding="utf-8"
    ) as file:
        rows = list(csv.DictReader(file))

    assert len(rows) == 200
    print("200-row CSV input test passed")


def test_valid_payment():
    row = {
        "payment_id": "PAYTEST",
        "amount": "1500",
        "payment_mode": "UPI",
        "status": "SUCCESS"
    }

    payment = validate_payment(row)

    assert payment["amount"] == 1500
    assert payment["payment_mode"] == "UPI"

    print("Valid payment test passed")


def test_invalid_amount():
    row = {
        "payment_id": "PAYTEST",
        "amount": "invalid",
        "payment_mode": "UPI",
        "status": "SUCCESS"
    }

    try:
        validate_payment(row)
    except InvalidAmountError as error:
        assert isinstance(error.__cause__, ValueError)
    else:
        raise AssertionError("Invalid amount was not rejected")

    print("Invalid amount and exception chaining test passed")


def test_missing_key():
    row = {
        "payment_id": "PAYTEST",
        "amount": "1500",
        "payment_mode": "UPI"
    }

    try:
        validate_payment(row)
    except KeyError:
        pass
    else:
        raise AssertionError("Missing field was not rejected")

    print("Missing field test passed")


def test_custom_exception_hierarchy():
    assert issubclass(ValidationError, PaymentError)
    assert issubclass(ReconciliationError, PaymentError)
    assert issubclass(InvalidAmountError, ValidationError)

    print("Custom exception hierarchy test passed")


def test_audit_context_manager():
    with tempfile.TemporaryDirectory() as directory:
        audit_path = Path(directory) / "audit.log"

        with audit_logger(audit_path) as audit:
            audit.write("Test audit entry\n")

        assert audit.closed

        content = audit_path.read_text(encoding="utf-8")

        assert "Test audit entry" in content
        assert "Ingestion finished" in content

    print("Audit context manager test passed")


def test_full_ingestion():
    valid, failures, totals = process_payments()

    assert len(valid) == 190
    assert sum(failures.values()) == 10

    assert failures["InvalidAmountError"] == 5
    assert failures["ValueError"] == 2
    assert failures["KeyError"] == 1
    assert failures["ReconciliationError"] == 1

    assert sum(totals.values()) > 0

    print("Full payment ingestion test passed")


def run_tests():
    print("RUNNING PAYMENT INGESTION TESTS\n")

    test_input_file()
    test_valid_payment()
    test_invalid_amount()
    test_missing_key()
    test_custom_exception_hierarchy()
    test_audit_context_manager()
    test_full_ingestion()

    print("\nAll tests passed")


if __name__ == "__main__":
    run_tests()
