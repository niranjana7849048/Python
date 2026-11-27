from main import Applicant, process_applicants, parse_integer


applicants: list[Applicant] = [
    Applicant(1, "Asha", 25, 1.65, 55, 10),
    Applicant(2, "Bala", 32, 1.70, 68, 15),
    Applicant(3, "Charan", 28, 1.75, 85, 10),
    Applicant(4, "Deepa", 42, 1.60, 58, 15),
    Applicant(5, "Eshan", 48, 1.72, 90, 10),
    Applicant(6, "Farah", 35, 1.68, 70, 5),
    Applicant(7, "Gokul", 55, 1.75, 78, 15),
    Applicant(8, "Hema", 22, 1.60, 45, 5),
]


results = process_applicants(applicants)

print("\nINSURANCE PREMIUM REPORT")
print("-" * 90)
print(
    f"{'ID':<5}{'Name':<12}{'Age':<8}"
    f"{'BMI':<10}{'Category':<15}{'Loading %':<13}{'Premium':>12}"
)
print("-" * 90)

for applicant, category, bmi, loading, premium in results:
    print(
        f"{applicant.applicant_id:<5}"
        f"{applicant.name:<12}"
        f"{applicant.age:<8}"
        f"{bmi:<10.2f}"
        f"{category:<15}"
        f"{loading:<13.2f}"
        f"{premium:>12.2f}"
    )

print("-" * 90)
print(f"Total applicants submitted: {len(applicants)}")
print(f"Successfully processed: {len(results)}")

print("\nTYPE CONVERSION TESTS")
print("-" * 40)

valid_age: int | None = parse_integer("25")
invalid_age: int | None = parse_integer("abc")
empty_age: int | None = parse_integer("")

print(f"Converted age: {valid_age}")
print(f"Invalid conversion result: {invalid_age}")
print(f"Empty input result: {empty_age}")