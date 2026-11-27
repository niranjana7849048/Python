from main import (
    Policy,
    PolicyStatus,
    MotorPolicy,
    HealthPolicy,
    TravelPolicy,
    HomePolicy,
    generate_policy_report,
    calculate_region_totals
)


policies: list[Policy] = [
    MotorPolicy("MOT101", "Arun", 500000, PolicyStatus.ACTIVE),
    HealthPolicy("HLT102", "Bala", 30, 500000, PolicyStatus.ACTIVE),
    TravelPolicy("TRV103", "Charan", 10, 300000, PolicyStatus.DRAFT),
    MotorPolicy("MOT104", "Deepa", 800000, PolicyStatus.ACTIVE),
    HealthPolicy("HLT105", "Eshan", 55, 700000, PolicyStatus.LAPSED),
    TravelPolicy("TRV106", "Farah", 15, 500000, PolicyStatus.ACTIVE),
    HomePolicy("HOM107", "Gokul", 4000000, PolicyStatus.ACTIVE),
    HomePolicy("HOM108", "Hema", 6000000, PolicyStatus.CANCELLED)
]


generate_policy_report(policies)

print("\nREGIONAL MONTHLY PREMIUM COLLECTIONS")
print("-" * 60)

regions: list[str] = ["North", "South", "East", "West"]

monthly_collections: list[list[float]] = [
    [12000, 15000, 18000],
    [20000, 22000, 25000],
    [10000, 13000, 14000],
    [16000, 17000, 19000]
]

print(f"{'Region':<12}{'Month 1':>12}{'Month 2':>12}{'Month 3':>12}{'Total':>12}")
print("-" * 60)

row_totals, column_totals = calculate_region_totals(monthly_collections)

for index, region in enumerate(regions):
    row: list[float] = monthly_collections[index]

    print(
        f"{region:<12}"
        f"{row[0]:>12.2f}"
        f"{row[1]:>12.2f}"
        f"{row[2]:>12.2f}"
        f"{row_totals[index]:>12.2f}"
    )

print("-" * 60)
print(
    f"{'Total':<12}"
    f"{column_totals[0]:>12.2f}"
    f"{column_totals[1]:>12.2f}"
    f"{column_totals[2]:>12.2f}"
    f"{sum(row_totals):>12.2f}"
)

print(f"\nTotal policies: {len(policies)}")
print(f"Total premium amount: {sum(policy.calculate_premium() for policy in policies):.2f}")