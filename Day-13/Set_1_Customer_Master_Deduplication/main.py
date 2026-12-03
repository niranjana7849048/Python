from dataclasses import dataclass
from typing import NamedTuple, Protocol
import sys


class Customer:
    def __init__(self, name: str, email: str, phone: str):
        self.name = self.clean_name(name)
        self.email = self.normalise_email(email)
        self.phone = self.mask_phone(phone)

    @staticmethod
    def normalise_email(email: str) -> str:
        return email.strip().casefold()

    @staticmethod
    def clean_name(name: str) -> str:
        return " ".join(name.strip().split()).title()

    @staticmethod
    def mask_phone(phone: str) -> str:
        cleaned = "".join(char for char in phone if char.isdigit())

        if len(cleaned) < 4:
            return "*" * len(cleaned)

        return "*" * (len(cleaned) - 4) + cleaned[-4:]

    @staticmethod
    def split_full_name(name: str) -> tuple[str, str]:
        parts = " ".join(name.strip().split()).split(" ", 1)

        first_name = parts[0]
        last_name = parts[1] if len(parts) > 1 else ""

        return first_name, last_name

    @classmethod
    def from_csv_line(cls, line: str):
        parts = line.strip().split(",")

        if len(parts) != 3:
            raise ValueError("CSV line must contain name, email and phone.")

        name, email, phone = parts
        return cls(name, email, phone)

    def __eq__(self, other):
        if not isinstance(other, Customer):
            return NotImplemented

        return self.email == other.email

    def __hash__(self):
        return hash(self.email)

    def __repr__(self):
        return (
            f"Customer(name={self.name!r}, "
            f"email={self.email!r}, phone={self.phone!r})"
        )

    def __str__(self):
        return f"{self.name} ({self.email})"


@dataclass(frozen=True)
class FrozenCustomer:
    name: str
    email: str
    phone: str

    def __post_init__(self):
        object.__setattr__(self, "name", Customer.clean_name(self.name))
        object.__setattr__(
            self, "email", Customer.normalise_email(self.email)
        )
        object.__setattr__(
            self, "phone", Customer.mask_phone(self.phone)
        )


class CustomerTuple(NamedTuple):
    name: str
    email: str
    phone: str


class Notifier(Protocol):
    def send(self, recipient: str, message: str) -> str:
        ...


class EmailNotifier:
    def send(self, recipient: str, message: str) -> str:
        return f"Email sent to {recipient}: {message}"


class SmsNotifier:
    def send(self, recipient: str, message: str) -> str:
        return f"SMS sent to {recipient}: {message}"


def notify_customer(
    notifier: Notifier,
    recipient: str,
    message: str
):
    print(notifier.send(recipient, message))


def demonstrate_string_behaviour():
    print("\nSTRING HANDLING DEMONSTRATION")

    original = "  NIRANJANA   KUMAR  "
    cleaned = " ".join(original.strip().split()).casefold()

    print("Original:", repr(original))
    print("Cleaned :", cleaned)

    first_name, last_name = Customer.split_full_name(
        "  Niranjana    Kumar  "
    )

    print("First name:", first_name)
    print("Last name :", last_name)

    phone = "9876543210"
    masked = Customer.mask_phone(phone)

    print("Original phone:", phone)
    print("Masked phone  :", masked)

    # Strings are immutable: replace creates a new string.
    original_text = "customer"
    original_id = id(original_text)
    modified_text = original_text.replace("customer", "client")

    print("\nSTRING IMMUTABILITY")
    print("Before:", original_text)
    print("After :", modified_text)
    print("Original unchanged:", original_text == "customer")
    print("Original ID:", original_id)
    print("Modified ID:", id(modified_text))

    # String interning demonstration.
    first = sys.intern("crm_customer")
    second = sys.intern("crm_customer")

    print("\nSTRING INTERNING")
    print("First ID :", id(first))
    print("Second ID:", id(second))
    print("Same object:", first is second)


def compare_value_objects():
    print("\nVALUE OBJECT COMPARISON")

    normal_customer = Customer(
        "Asha", "ASHA@example.com", "9876543210"
    )

    frozen_customer = FrozenCustomer(
        "Asha", "ASHA@example.com", "9876543210"
    )

    tuple_customer = CustomerTuple(
        "Asha", "ASHA@example.com", "9876543210"
    )

    print("Regular class :", normal_customer)
    print("Frozen dataclass:", frozen_customer)
    print("NamedTuple    :", tuple_customer)

    print("\nMUTABILITY TEST")

    try:
        frozen_customer.name = "Changed"
    except AttributeError:
        print("Frozen dataclass: modification rejected")

    try:
        tuple_customer.name = "Changed"
    except AttributeError:
        print("NamedTuple: modification rejected")

    print("\nHASH TEST")
    print("Frozen dataclass hash:", hash(frozen_customer))
    print("NamedTuple hash:", hash(tuple_customer))

    print("\nMEMORY SIZE COMPARISON")
    print(
        "Regular object shallow size:",
        sys.getsizeof(normal_customer)
    )
    print(
        "Regular object dictionary size:",
        sys.getsizeof(normal_customer.__dict__)
    )
    print(
        "Frozen dataclass shallow size:",
        sys.getsizeof(frozen_customer)
    )
    print(
        "NamedTuple shallow size:",
        sys.getsizeof(tuple_customer)
    )


def main():
    print("CUSTOMER MASTER DE-DUPLICATION")

    customer_records = [
        Customer("Asha Kumar", "ASHA@example.com", "9876543210"),
        Customer("  Asha Kumar ", "asha@EXAMPLE.com", "9876543210"),
        Customer("Ravi Kumar", "ravi@example.com", "9123456780"),
        Customer("Meena Das", "meena@example.com", "9988776655"),
        Customer("Ravi Kumar", " RAVI@example.com ", "9123456780")
    ]

    print("\nCUSTOMER RECORDS RECEIVED")
    for customer in customer_records:
        print(repr(customer))

    unique_customers = set(customer_records)

    print("\nDUPLICATE REMOVAL")
    print("Records received:", len(customer_records))
    print("Unique customers:", len(unique_customers))
    print("Duplicates removed:", len(customer_records) - len(unique_customers))

    print("\nUNIQUE CUSTOMER LIST")
    for customer in sorted(unique_customers, key=lambda item: item.email):
        print(customer)

    print("\nCLASS METHOD DEMONSTRATION")
    csv_customer = Customer.from_csv_line(
        "Kiran Raj,kiran@example.com,9000012345"
    )
    print(csv_customer)

    print("\nSTATIC METHOD DEMONSTRATION")
    print(
        "Normalised email:",
        Customer.normalise_email("  TEST@EXAMPLE.COM ")
    )
    print(
        "Cleaned name:",
        Customer.clean_name("  kiran    raj ")
    )

    demonstrate_string_behaviour()
    compare_value_objects()

    print("\nPROTOCOL DEMONSTRATION")
    email_notifier = EmailNotifier()
    sms_notifier = SmsNotifier()

    notify_customer(
        email_notifier,
        "asha@example.com",
        "Your CRM profile has been updated."
    )

    notify_customer(
        sms_notifier,
        "9876543210",
        "Your CRM profile has been updated."
    )


if __name__ == "__main__":
    main()