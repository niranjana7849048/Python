from typing import Literal


def calculate_energy_charge(units: float) -> float:
    if units < 0:
        raise ValueError("Units cannot be negative.")

    if units <= 100:
        charge: float = units * 1.50
    elif units <= 200:
        charge = (100 * 1.50) + ((units - 100) * 2.50)
    elif units <= 400:
        charge = (100 * 1.50) + (100 * 2.50) + ((units - 200) * 4.00)
    else:
        charge = (100 * 1.50) + (100 * 2.50) + (200 * 4.00) + ((units - 400) * 6.00)

    return charge


def get_fixed_charge(category: str) -> float:
    match category.lower():
        case "domestic":
            return 50.0
        case "commercial":
            return 150.0
        case "industrial":
            return 300.0
        case _:
            raise ValueError("Invalid consumer category.")


def calculate_bill(
    units: float,
    category: str,
    late_payment: bool = False,
    online_payment: bool = False
) -> dict[str, float]:

    energy_charge: float = calculate_energy_charge(units)
    fixed_charge: float = get_fixed_charge(category)

    subtotal: float = energy_charge + fixed_charge

    late_surcharge: float = 0.0
    if late_payment:
        late_surcharge = subtotal * 0.05

    # Parentheses make the intended operator precedence explicit.
    rebate: float = (subtotal + late_surcharge) * 0.02 if online_payment else 0.0

    total: float = subtotal + late_surcharge - rebate

    return {
        "energy_charge": energy_charge,
        "fixed_charge": fixed_charge,
        "late_surcharge": late_surcharge,
        "online_rebate": rebate,
        "total": total
    }


def generate_annual_statement(monthly_readings: list[float], category: str) -> None:
    print("\n12-MONTH ELECTRICITY STATEMENT")
    print("-" * 55)
    print(f"{'Month':<12}{'Units':>10}{'Bill Amount':>18}")
    print("-" * 55)

    for month, units in enumerate(monthly_readings, start=1):
        bill: dict[str, float] = calculate_bill(units, category)
        print(f"{month:<12}{units:>10.2f}{bill['total']:>18.2f}")

    print("-" * 55)


def accept_readings() -> list[float]:
    readings: list[float] = []

    while True:
        user_input: str = input("Enter units (or q to finish): ").strip()

        if user_input.lower() == "q":
            break

        try:
            units: float = float(user_input)

            if units < 0:
                print("Invalid reading. Units cannot be negative.")
                continue

            readings.append(units)

        except ValueError:
            print("Invalid input. Enter a numeric reading or q.")

    return readings
