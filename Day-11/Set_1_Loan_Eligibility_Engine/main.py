from dataclasses import dataclass


@dataclass
class Applicant:
    applicant_id: int
    name: str
    age: int
    monthly_income: float
    credit_score: int
    employment_type: str
    existing_loans: int
    existing_emi: float
    requested_emi: float


def validate_applicant(applicant: Applicant) -> bool:
    if applicant.age < 0:
        print(f"Applicant {applicant.name}: Invalid negative age.")
        return False

    if applicant.age == 0:
        print(f"Applicant {applicant.name}: Age cannot be zero.")
        return False

    if applicant.monthly_income <= 0:
        print(f"Applicant {applicant.name}: Income must be greater than zero.")
        return False

    if applicant.credit_score < 300 or applicant.credit_score > 900:
        print(f"Applicant {applicant.name}: Credit score must be between 300 and 900.")
        return False

    if applicant.existing_loans < 0:
        print(f"Applicant {applicant.name}: Existing loan count cannot be negative.")
        return False

    if applicant.existing_emi < 0 or applicant.requested_emi < 0:
        print(f"Applicant {applicant.name}: EMI values cannot be negative.")
        return False

    return True


def get_loan_product(credit_score: int) -> tuple[str, float]:
    match credit_score:
        case score if score >= 800:
            return "Premium Loan", 8.0
        case score if score >= 750:
            return "Preferred Loan", 9.0
        case score if score >= 700:
            return "Standard Loan", 10.0
        case score if score >= 650:
            return "Basic Loan", 12.0
        case _:
            return "Not Eligible", 0.0


def evaluate_loan(applicant: Applicant) -> tuple[str, str, float]:
    total_emi: float = applicant.existing_emi + applicant.requested_emi
    emi_ratio: float = total_emi / applicant.monthly_income

    if applicant.age < 21 or applicant.age > 60:
        return "Rejected", "Age criteria not satisfied", 0.0

    elif emi_ratio > 0.40:
        return "Rejected", "EMI exceeds 40% of income", 0.0

    elif applicant.credit_score < 650:
        return "Rejected", "Credit score is too low", 0.0

    elif applicant.employment_type.lower() not in ["salaried", "self-employed"]:
        return "Rejected", "Unsupported employment type", 0.0

    elif applicant.existing_loans > 2:
        return "Rejected", "Existing loan limit exceeded", 0.0

    else:
        product, rate = get_loan_product(applicant.credit_score)

        if product != "Not Eligible":
            return "Approved", "All eligibility rules satisfied", rate
        else:
            return "Rejected", "No suitable loan product", 0.0


def process_applicants(
    applicants: list[Applicant]
) -> list[tuple[Applicant, str, str, float]]:

    results: list[tuple[Applicant, str, str, float]] = []
    approval_count: int = 0
    daily_approval_limit: int = 3

    for applicant in applicants:

        if not validate_applicant(applicant):
            continue

        status, reason, rate = evaluate_loan(applicant)

        product: str = "Not Applicable"

        if status == "Approved":
            product, rate = get_loan_product(applicant.credit_score)
            approval_count += 1

        results.append((applicant, status, product, rate))

        if approval_count >= daily_approval_limit:
            print(f"Daily approval limit of {daily_approval_limit} reached.")
            break

    else:
        print("All applicant records processed. Daily approval limit not reached.")

    return results