from main import (
    Customer,
    FrozenCustomer,
    CustomerTuple,
    EmailNotifier,
    SmsNotifier,
    notify_customer
)


def test_customer_equality():
    first = Customer(
        "Asha Kumar", "ASHA@example.com", "9876543210"
    )

    duplicate = Customer(
        "Asha Kumar", "asha@EXAMPLE.com", "9876543210"
    )

    different = Customer(
        "Ravi Kumar", "ravi@example.com", "9123456780"
    )

    assert first == duplicate
    assert hash(first) == hash(duplicate)
    assert first != different

    customers = {first, duplicate, different}

    assert len(customers) == 2

    print("Customer equality and hashing tests passed.")
    print("Set size after duplicate removal:", len(customers))


def test_value_objects():
    frozen = FrozenCustomer(
        "Asha Kumar", "ASHA@example.com", "9876543210"
    )

    named_tuple = CustomerTuple(
        "Asha Kumar", "ASHA@example.com", "9876543210"
    )

    assert frozen.email == "asha@example.com"
    assert named_tuple.email == "ASHA@example.com"

    print("Frozen dataclass hashable:", isinstance(hash(frozen), int))
    print("NamedTuple hashable:", isinstance(hash(named_tuple), int))


def test_class_and_static_methods():
    customer = Customer.from_csv_line(
        "Ravi Kumar,ravi@example.com,9123456780"
    )

    assert customer.email == "ravi@example.com"
    assert Customer.normalise_email(" TEST@EXAMPLE.COM ") == (
        "test@example.com"
    )

    print("Alternative constructor test passed.")
    print("Static validation/normalisation helper test passed.")


def test_protocol():
    notifiers = [
        EmailNotifier(),
        SmsNotifier()
    ]

    recipients = [
        "asha@example.com",
        "9876543210"
    ]

    for notifier, recipient in zip(notifiers, recipients):
        notify_customer(
            notifier,
            recipient,
            "Your customer record is updated."
        )


def main():
    print("CUSTOMER MASTER TEST DRIVER")
    print("=" * 45)

    test_customer_equality()
    test_value_objects()
    test_class_and_static_methods()

    print("\nPROTOCOL TEST")
    test_protocol()

    print("\nAll driver tests completed.")


if __name__ == "__main__":
    main()