from main import (
    Student,
    DiscountRule,
    ALL_DISCOUNTS,
    apply_discount_rules,
    procedural_fee_calculation,
    functional_fee_calculation,
    create_students,
    demonstrate_closure,
)


def run_tests():
    students = create_students()

    assert len(students) == 5

    # Callable class
    ten_percent = DiscountRule("Test", 10)
    assert ten_percent(1000) == 900

    # Sequential discount application
    final_fee = apply_discount_rules(100000, ALL_DISCOUNTS)
    assert final_fee == 68400

    # Verify the discount order
    first_early = ALL_DISCOUNTS[0](100000)
    then_sibling = ALL_DISCOUNTS[1](first_early)
    then_scholarship = ALL_DISCOUNTS[2](then_sibling)

    assert first_early == 90000
    assert then_sibling == 85500
    assert then_scholarship == 68400

    # Reversing the order gives the same result for percentage discounts.
    reversed_fee = apply_discount_rules(
        100000,
        list(reversed(ALL_DISCOUNTS)),
    )
    assert reversed_fee == 68400

    # Original and refactored implementations
    original = procedural_fee_calculation(students)
    refactored = functional_fee_calculation(students)

    assert original == refactored

    # Constructor reference
    student = Student.from_dict({
        "student_id": "S200",
        "name": "Test",
        "annual_fee": 50000,
        "early_bird": True,
        "has_sibling": False,
        "scholarship": False,
    })

    assert student.student_id == "S200"

    # Bound methods
    assert student.get_fee() == 50000
    assert student.display_name() == "TEST"

    # Sorting using bound method
    sorted_students = sorted(students, key=Student.sort_key)
    names = [student.name for student in sorted_students]
    assert names == sorted(names, key=str.casefold)

    # Closure fix
    percentages = [10, 20, 30]

    fixed_rules = [
        lambda amount, percentage=percentage:
            amount * (1 - percentage / 100)
        for percentage in percentages
    ]

    assert [rule(1000) for rule in fixed_rules] == [
        900,
        800,
        700,
    ]

    print("All Set 2 tests passed.")
    print(f"Students tested: {len(students)}")
    print(f"Final fee after all discounts: Rs.{final_fee:,.2f}")
    print("Procedural and functional results match.")
    print("Bound method and constructor tests passed.")
    print("Closure late-binding fix passed.")


if __name__ == "__main__":
    run_tests()
