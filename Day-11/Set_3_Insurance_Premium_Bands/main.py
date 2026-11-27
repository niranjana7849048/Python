from dataclasses import dataclass


@dataclass
class Applicant:
    applicant_id: int
    name: str
    age: int
    height_m: float
    weight_kg: float
    policy_term: int


def calculate_bmi(height_m: float, weight_kg: float) -> float:
    if height_m <= 0 or weight_kg <= 0:
        raise ValueError("Height and weight must be positive.")

    bmi: float = weight_kg / (height_m ** 2)
    return bmi


def classify_bmi(bmi: float) -> tuple[str, float]:
    if bmi < 18.5:
        category: str = "Underweight"
        loading: float = 5.0

    elif bmi <= 24.9:
        category = "Normal"
        loading = 0.0

    elif bmi < 30:
        category = "Overweight"
        loading = 10.0

    else:
        category = "Obese"

        if bmi <= 35:
            loading = 20.0
        else:
            loading = 30.0

    return category, loading


def get_base_premium(age: int, policy_term: int) -> float:
    match (age, policy_term):
        case (a, t) if 18 <= a <= 30 and t <= 10:
            return 5000.0
        case (a, t) if 18 <= a <= 30 and t > 10:
            return 6500.0
        case (a, t) if 31 <= a <= 45 and t <= 10:
            return 7000.0
        case (a, t) if 31 <= a <= 45 and t > 10:
            return 8500.0
        case (a, t) if 46 <= a <= 60 and t <= 10:
            return 10000.0
        case (a, t) if 46 <= a <= 60 and t > 10:
            return 12000.0
        case _:
            return 0.0


def validate_applicant(applicant: Applicant) -> bool:
    if applicant.age < 18 or applicant.age > 60:
        return False

    if applicant.height_m <= 0 or applicant.weight_kg <= 0:
        return False

    if applicant.policy_term not in [5, 10, 15]:
        return False

    try:
        bmi: float = calculate_bmi(applicant.height_m, applicant.weight_kg)
        if bmi > 35:
            return False
    except ValueError:
        return False

    return True


def calculate_premium(applicant: Applicant) -> tuple[str, float, float, float]:
    if not validate_applicant(applicant):
        return "Ineligible", 0.0, 0.0, 0.0

    bmi: float = calculate_bmi(applicant.height_m, applicant.weight_kg)
    bmi_category, loading = classify_bmi(bmi)

    base_premium: float = get_base_premium(
        applicant.age,
        applicant.policy_term
    )

    # Parentheses ensure loading is calculated before adding it to the base.
    final_premium: float = base_premium * (1 + loading / 100)

    return bmi_category, bmi, loading, final_premium


def process_applicants(
    applicants: list[Applicant]
) -> list[tuple[Applicant, str, float, float, float]]:

    results: list[tuple[Applicant, str, float, float, float]] = []

    for applicant in applicants:
        if not validate_applicant(applicant):
            print(f"Applicant {applicant.name} is ineligible. Batch processing stopped.")
            break

        category, bmi, loading, premium = calculate_premium(applicant)

        results.append((applicant, category, bmi, loading, premium))

    else:
        print("All eight applicants passed batch validation.")

    return results


def parse_integer(value: str) -> int | None:
    try:
        cleaned_value: str = value.strip()

        if cleaned_value == "":
            print("Input cannot be empty.")
            return None

        converted_value: int = int(cleaned_value)
        return converted_value

    except ValueError:
        print(f"Conversion error: '{value}' is not a valid integer.")
        return None