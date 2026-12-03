
import csv
from collections import Counter, defaultdict
from contextlib import contextmanager
from datetime import datetime
from pathlib import Path


BASE_DIR = Path(__file__).parent
INPUT_FILE = BASE_DIR / "payments.csv"
AUDIT_FILE = BASE_DIR / "audit.log"
REPORT_FILE = BASE_DIR / "error_summary.txt"


class PaymentError(Exception):
    pass


class ValidationError(PaymentError):
    pass


class ReconciliationError(PaymentError):
    pass


class InvalidAmountError(ValidationError):
    pass


class PaymentFileError(PaymentError):
    pass


REQUIRED_FIELDS = {
    "payment_id",
    "amount",
    "payment_mode",
    "status"
}


@contextmanager
def audit_logger(file_path):
    log_file = open(file_path, "a", encoding="utf-8")

    try:
        log_file.write(
            f"\n--- Ingestion started: {datetime.now()} ---\n"
        )
        yield log_file
    finally:
        log_file.write(
            f"--- Ingestion finished: {datetime.now()} ---\n"
        )
        log_file.close()


def create_sample_csv():
    rows = []

    modes = ["UPI", "CARD", "NETBANKING", "WALLET"]

    for index in range(1, 201):
        amount = 100 + (index * 25) % 5000
        mode = modes[index % len(modes)]

        rows.append({
            "payment_id": f"PAY{index:03}",
            "amount": str(amount),
            "payment_mode": mode,
            "status": "SUCCESS"
        })

    rows[10]["amount"] = "-500"
    rows[25]["amount"] = "invalid"
    rows[40]["payment_mode"] = ""
    rows[55].pop("status")
    rows[70]["amount"] = "0"
    rows[85]["status"] = "FAILED"
    rows[100]["amount"] = "abc"
    rows[115]["payment_mode"] = "UNKNOWN"
    rows[130].pop("amount")
    rows[145]["amount"] = "-250"

    with open(INPUT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=[
                "payment_id",
                "amount",
                "payment_mode",
                "status"
            ]
        )
        writer.writeheader()
        writer.writerows(rows)


def validate_payment(row):
    missing_fields = REQUIRED_FIELDS - row.keys()

    if missing_fields:
        raise KeyError(
            f"Missing fields: {', '.join(sorted(missing_fields))}"
        )

    payment_id = row["payment_id"].strip()
    payment_mode = row["payment_mode"].strip().upper()
    status = row["status"].strip().upper()

    if not payment_id:
        raise ValueError("Payment ID cannot be empty")

    if not payment_mode:
        raise ValueError("Payment mode cannot be empty")

    if payment_mode not in {
        "UPI", "CARD", "NETBANKING", "WALLET"
    }:
        raise ValueError(f"Unsupported payment mode: {payment_mode}")

    if status not in {"SUCCESS", "FAILED"}:
        raise ValueError(f"Invalid payment status: {status}")

    try:
        amount = float(row["amount"])
    except ValueError as error:
        raise InvalidAmountError(
            f"Invalid amount for {payment_id}: {row['amount']}"
        ) from error

    if amount <= 0:
        cause = ValueError("Amount must be greater than zero")
        raise InvalidAmountError(
            f"Invalid amount for {payment_id}: {amount}"
        ) from cause

    return {
        "payment_id": payment_id,
        "amount": amount,
        "payment_mode": payment_mode,
        "status": status
    }


def reconcile_payment(payment):
    if payment["status"] == "FAILED":
        raise ReconciliationError(
            f"Payment {payment['payment_id']} was not successful"
        )


def process_payments():
    valid_payments = []
    failures = Counter()
    totals_by_mode = defaultdict(float)

    with audit_logger(AUDIT_FILE) as audit:
        try:
            with open(
                INPUT_FILE,
                "r",
                newline="",
                encoding="utf-8"
            ) as file:
                reader = csv.DictReader(file)

                for line_number, row in enumerate(reader, start=2):
                    try:
                        payment = validate_payment(row)
                        reconcile_payment(payment)

                        valid_payments.append(payment)
                        totals_by_mode[payment["payment_mode"]] += (
                            payment["amount"]
                        )

                    except InvalidAmountError as error:
                        failures["InvalidAmountError"] += 1
                        audit.write(
                            f"Line {line_number}: {error}\n"
                        )

                    except KeyError as error:
                        failures["KeyError"] += 1
                        audit.write(
                            f"Line {line_number}: {error}\n"
                        )

                    except ValueError as error:
                        failures["ValueError"] += 1
                        audit.write(
                            f"Line {line_number}: {error}\n"
                        )

                    except ReconciliationError as error:
                        failures["ReconciliationError"] += 1
                        audit.write(
                            f"Line {line_number}: {error}\n"
                        )

                    except ValidationError as error:
                        failures["ValidationError"] += 1
                        audit.write(
                            f"Line {line_number}: {error}\n"
                        )

                    except PaymentError as error:
                        failures["PaymentError"] += 1
                        audit.write(
                            f"Line {line_number}: {error}\n"
                        )

        except FileNotFoundError as error:
            raise PaymentFileError(
                f"Payment file not found: {INPUT_FILE}"
            ) from error

    write_error_report(failures, totals_by_mode)

    return valid_payments, failures, totals_by_mode


def write_error_report(failures, totals_by_mode):
    with open(REPORT_FILE, "w", encoding="utf-8") as report:
        report.write("PAYMENT INGESTION ERROR SUMMARY\n")
        report.write("=" * 35 + "\n\n")

        report.write("Failures by error type:\n")

        for error_type, count in failures.items():
            report.write(f"{error_type}: {count}\n")

        report.write(
            f"\nTotal failures: {sum(failures.values())}\n"
        )

        report.write("\nSuccessful payment totals by mode:\n")

        for mode, total in sorted(totals_by_mode.items()):
            report.write(f"{mode}: Rs.{total:,.2f}\n")


def demonstrate_anti_patterns():
    print("\nEXCEPTION HANDLING ANTI-PATTERNS")

    print("Before: bare except catches every exception.")
    print("After: catch only the expected exception types.")

    print("Before: pass silently hides failures.")
    print("After: log the error and continue processing.")


def main():
    create_sample_csv()

    valid, failures, totals = process_payments()

    print("PAYMENT FILE INGESTION")
    print("Input rows: 200")
    print(f"Successful payments: {len(valid)}")
    print(f"Failed payments: {sum(failures.values())}")

    print("\nFAILURES BY ERROR TYPE")

    for error_type, count in failures.items():
        print(f"{error_type}: {count}")

    print("\nTOTAL AMOUNT BY PAYMENT MODE")

    for mode, total in sorted(totals.items()):
        print(f"{mode}: Rs.{total:,.2f}")

    print("\nGenerated files:")
    print("payments.csv")
    print("audit.log")
    print("error_summary.txt")

    demonstrate_anti_patterns()


if __name__ == "__main__":
    main()
