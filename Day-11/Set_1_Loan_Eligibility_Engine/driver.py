from main import Applicant, process_applicants


applicants: list[Applicant] = [
    Applicant(1, "Asha", 25, 60000, 780, "Salaried", 1, 5000, 10000),
    Applicant(2, "Bala", -3, 50000, 750, "Salaried", 0, 0, 5000),
    Applicant(3, "Charan", 32, 0, 720, "Salaried", 0, 0, 5000),
    Applicant(4, "Deepa", 29, 50000, 950, "Salaried", 0, 0, 5000),
    Applicant(5, "Eshan", 19, 50000, 720, "Salaried", 0, 0, 5000),
    Applicant(6, "Farah", 40, 50000, 680, "Salaried", 0, 5000, 15000),
    Applicant(7, "Gokul", 50, 50000, 820, "Salaried", 3, 5000, 5000),
    Applicant(8, "Hema", 35, 80000, 640, "Salaried", 1, 5000, 10000),
    Applicant(9, "Ishan", 30, 40000, 750, "Salaried", 1, 10000, 10000),
    Applicant(10, "Jaya", 35, 80000, 820, "Self-employed", 1, 5000, 10000),
]


results = process_applicants(applicants)

print("\nLOAN ELIGIBILITY DECISION TABLE")
print("-" * 100)
print(f"{'ID':<5}{'Name':<12}{'Age':<8}{'Income':<12}{'Credit':<10}{'Status':<12}{'Product':<20}{'Rate':<10}")
print("-" * 100)

for applicant, status, product, rate in results:
    print(
        f"{applicant.applicant_id:<5}"
        f"{applicant.name:<12}"
        f"{applicant.age:<8}"
        f"{applicant.monthly_income:<12.2f}"
        f"{applicant.credit_score:<10}"
        f"{status:<12}"
        f"{product:<20}"
        f"{rate:<10.2f}"
    )

print("-" * 100)
print(f"Total applicants submitted: {len(applicants)}")
print(f"Applicants evaluated: {len(results)}")
print(f"Approved applications: {sum(1 for item in results if item[1] == 'Approved')}")
print(f"Rejected applications: {sum(1 for item in results if item[1] == 'Rejected')}")
