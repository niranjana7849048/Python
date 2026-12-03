
from dataclasses import dataclass
from functools import reduce
from typing import Callable


@dataclass
class Student:
    student_id: str
    name: str
    annual_fee: float
    early_bird: bool
    has_sibling: bool
    scholarship: bool

    @classmethod
    def from_dict(cls, data):
        return cls(
            student_id=data["student_id"],
            name=data["name"],
            annual_fee=data["annual_fee"],
            early_bird=data["early_bird"],
            has_sibling=data["has_sibling"],
            scholarship=data["scholarship"],
        )

    def sort_key(self):
        return self.name.casefold()

    def get_fee(self):
        return self.annual_fee

    def display_name(self):
        return self.name.upper()

    def __str__(self):
        return (
            f"{self.student_id} | {self.name:<10} | "
            f"Rs.{self.annual_fee:,.2f}"
        )


class DiscountRule:
    def __init__(self, name: str, percentage: float):
        if not 0 <= percentage <= 100:
            raise ValueError("Discount percentage must be between 0 and 100")

        self.name = name
        self.percentage = percentage

    def __call__(self, amount: float) -> float:
        return amount * (1 - self.percentage / 100)

    def __repr__(self):
        return f"DiscountRule({self.name!r}, {self.percentage}%)"


def apply_discount_rules(
    amount: float,
    rules: list[DiscountRule],
) -> float:
    return reduce(lambda current, rule: rule(current), rules, amount)


def get_applicable_discounts(student: Student):
    rules = []

    if student.early_bird:
        rules.append(early_bird_discount)

    if student.has_sibling:
        rules.append(sibling_discount)

    if student.scholarship:
        rules.append(scholarship_discount)

    return rules


early_bird_discount = DiscountRule("Early-bird", 10)
sibling_discount = DiscountRule("Sibling", 5)
scholarship_discount = DiscountRule("Scholarship", 20)

ALL_DISCOUNTS = [
    early_bird_discount,
    sibling_discount,
    scholarship_discount,
]


def procedural_fee_calculation(students):
    """Original procedural implementation."""
    results = []

    for student in students:
        fee = student.annual_fee

        if student.early_bird:
            fee = fee - (fee * 0.10)

        if student.has_sibling:
            fee = fee - (fee * 0.05)

        if student.scholarship:
            fee = fee - (fee * 0.20)

        results.append((student.name, fee))

    return results


def functional_fee_calculation(students):
    """Refactored implementation with comprehensions and callables."""
    return [
        (
            student.name,
            apply_discount_rules(
                student.annual_fee,
                get_applicable_discounts(student),
            ),
        )
        for student in students
    ]


def create_students():
    student_data = [
        {
            "student_id": "S101",
            "name": "Asha",
            "annual_fee": 100000,
            "early_bird": True,
            "has_sibling": True,
            "scholarship": True,
        },
        {
            "student_id": "S102",
            "name": "Ravi",
            "annual_fee": 80000,
            "early_bird": True,
            "has_sibling": False,
            "scholarship": False,
        },
        {
            "student_id": "S103",
            "name": "Meena",
            "annual_fee": 90000,
            "early_bird": False,
            "has_sibling": True,
            "scholarship": True,
        },
        {
            "student_id": "S104",
            "name": "Kiran",
            "annual_fee": 75000,
            "early_bird": False,
            "has_sibling": False,
            "scholarship": False,
        },
        {
            "student_id": "S105",
            "name": "John",
            "annual_fee": 110000,
            "early_bird": True,
            "has_sibling": True,
            "scholarship": False,
        },
    ]

    # The class constructor reference is passed directly to map().
    return list(map(Student.from_dict, student_data))


def demonstrate_discount_order():
    amount = 100000

    print("DISCOUNT APPLICATION ORDER")
    print(f"Starting fee: Rs.{amount:,.2f}")

    current = amount

    for rule in ALL_DISCOUNTS:
        previous = current
        current = rule(current)
        print(
            f"{rule.name} ({rule.percentage}%): "
            f"Rs.{previous:,.2f} -> Rs.{current:,.2f}"
        )

    print(f"Final fee: Rs.{current:,.2f}")

    reversed_rules = list(reversed(ALL_DISCOUNTS))
    reversed_amount = apply_discount_rules(amount, reversed_rules)

    print(f"Final fee with reversed order: Rs.{reversed_amount:,.2f}")


def demonstrate_callable_usage(students):
    print("\nBOUND METHODS AND CONSTRUCTOR REFERENCES")

    sorted_students = sorted(students, key=Student.sort_key)
    print("Sorted by bound method:")
    for student in sorted_students:
        print(student)

    fees = list(map(Student.get_fee, students))
    print("Fees using bound method:", fees)

    uppercase_names = list(map(Student.display_name, students))
    print("Uppercase names using bound method:", uppercase_names)

    student_data = [
        {
            "student_id": "S106",
            "name": "Anu",
            "annual_fee": 60000,
            "early_bird": False,
            "has_sibling": False,
            "scholarship": True,
        },
        {
            "student_id": "S107",
            "name": "Dev",
            "annual_fee": 65000,
            "early_bird": True,
            "has_sibling": False,
            "scholarship": False,
        },
    ]

    new_students = list(map(Student.from_dict, student_data))
    print("Created using constructor reference:")
    for student in new_students:
        print(student)


def demonstrate_dispatch(student):
    dispatch_table: dict[str, Callable[[Student], str]] = {
        "name": Student.display_name,
        "fee": lambda item: f"Rs.{item.get_fee():,.2f}",
        "summary": str,
    }

    print("\nDICTIONARY DISPATCH TABLE")

    for action, operation in dispatch_table.items():
        print(f"{action}: {operation(student)}")


def demonstrate_closure():
    print("\nCLOSURE LATE-BINDING PROBLEM")

    percentages = [10, 20, 30]

    incorrect_rules = [
        lambda amount: amount * (1 - percentage / 100)
        for percentage in percentages
    ]

    print(
        "Incorrect results:",
        [rule(1000) for rule in incorrect_rules],
    )

    # Fix: capture the current loop value as a default argument.
    correct_rules = [
        lambda amount, percentage=percentage:
            amount * (1 - percentage / 100)
        for percentage in percentages
    ]

    print(
        "Correct results:",
        [rule(1000) for rule in correct_rules],
    )


def main():
    students = create_students()

    print("STEP 1 - STUDENT FEE DETAILS")
    for student in students:
        print(student)

    print("\nSTEP 2 - CALLABLE DISCOUNT RULES")
    for rule in ALL_DISCOUNTS:
        print(f"{rule.name}: {rule.percentage}%")

    demonstrate_discount_order()

    print("\nSTEP 3 - PROCEDURAL AND FUNCTIONAL RESULTS")

    original_results = procedural_fee_calculation(students)
    refactored_results = functional_fee_calculation(students)

    print("Procedural results:")
    for name, fee in original_results:
        print(f"{name:<10}: Rs.{fee:,.2f}")

    print("Functional results:")
    for name, fee in refactored_results:
        print(f"{name:<10}: Rs.{fee:,.2f}")

    print(
        "Results match:",
        original_results == refactored_results,
    )

    demonstrate_callable_usage(students)
    demonstrate_dispatch(students[0])
    demonstrate_closure()


if __name__ == "__main__":
    main()
