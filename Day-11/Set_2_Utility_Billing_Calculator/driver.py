from main import calculate_bill, generate_annual_statement, accept_readings


def display_bill(units: float, category: str, late: bool, online: bool) -> None:
    bill: dict[str, float] = calculate_bill(units, category, late, online)

    print("\nELECTRICITY BILL")
    print("-" * 40)
    print(f"{'Units consumed:':<22}{units:>12.2f}")
    print(f"{'Category:':<22}{category:>12}")
    print(f"{'Energy charge:':<22}{bill['energy_charge']:>12.2f}")
    print(f"{'Fixed charge:':<22}{bill['fixed_charge']:>12.2f}")
    print(f"{'Late surcharge:':<22}{bill['late_surcharge']:>12.2f}")
    print(f"{'Online rebate:':<22}{bill['online_rebate']:>12.2f}")
    print("-" * 40)
    print(f"{'Final bill:':<22}{bill['total']:>12.2f}")


if __name__ == "__main__":
    display_bill(150, "domestic", False, True)

    monthly_readings: list[float] = [
        80, 120, 175, 220, 300, 350,
        410, 450, 390, 250, 180, 100
    ]

    generate_annual_statement(monthly_readings, "domestic")

    print("\nMANUAL READING INPUT")
    readings: list[float] = accept_readings()

    print(f"Valid readings received: {len(readings)}")
    for reading in readings:
        print(f"Recorded consumption: {reading:.2f} units")