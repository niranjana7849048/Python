from abc import ABC, abstractmethod
from enum import Enum


class PolicyStatus(Enum):
    DRAFT = "Draft"
    ACTIVE = "Active"
    LAPSED = "Lapsed"
    CANCELLED = "Cancelled"


class Policy(ABC):
    def __init__(
        self,
        policy_number: str,
        customer_name: str,
        status: PolicyStatus
    ) -> None:
        self.policy_number = policy_number
        self.customer_name = customer_name
        self.status = status

    @property
    def policy_number(self) -> str:
        return self.__policy_number

    @policy_number.setter
    def policy_number(self, value: str) -> None:
        if not value.strip():
            raise ValueError("Policy number cannot be empty.")

        self.__policy_number = value

    @abstractmethod
    def calculate_premium(self) -> float:
        pass

    def display_policy(self) -> None:
        print(
            f"{self.policy_number:<12}"
            f"{self.customer_name:<15}"
            f"{self.status.value:<12}"
            f"{self.calculate_premium():>12.2f}"
        )


class MotorPolicy(Policy):
    def __init__(
        self,
        policy_number: str,
        customer_name: str,
        vehicle_value: float,
        status: PolicyStatus
    ) -> None:
        super().__init__(policy_number, customer_name, status)
        self.vehicle_value = vehicle_value

    def calculate_premium(self) -> float:
        return self.vehicle_value * 0.03


class HealthPolicy(Policy):
    def __init__(
        self,
        policy_number: str,
        customer_name: str,
        age: int,
        coverage_amount: float,
        status: PolicyStatus
    ) -> None:
        super().__init__(policy_number, customer_name, status)
        self.age = age
        self.coverage_amount = coverage_amount

    def calculate_premium(self) -> float:
        age_factor: float = 1.0

        if self.age > 50:
            age_factor = 1.5
        elif self.age > 35:
            age_factor = 1.2

        return self.coverage_amount * 0.02 * age_factor


class TravelPolicy(Policy):
    def __init__(
        self,
        policy_number: str,
        customer_name: str,
        travel_days: int,
        coverage_amount: float,
        status: PolicyStatus
    ) -> None:
        super().__init__(policy_number, customer_name, status)
        self.travel_days = travel_days
        self.coverage_amount = coverage_amount

    def calculate_premium(self) -> float:
        return self.travel_days * 100 + self.coverage_amount * 0.005


# New policy type: existing policy classes remain unchanged.
class HomePolicy(Policy):
    def __init__(
        self,
        policy_number: str,
        customer_name: str,
        property_value: float,
        status: PolicyStatus
    ) -> None:
        super().__init__(policy_number, customer_name, status)
        self.property_value = property_value

    def calculate_premium(self) -> float:
        return self.property_value * 0.01


def generate_policy_report(policies: list[Policy]) -> None:
    print("\nINSURANCE POLICY REPORT")
    print("-" * 55)
    print(f"{'Policy No.':<12}{'Customer':<15}{'Status':<12}{'Premium':>12}")
    print("-" * 55)

    for policy in policies:
        policy.display_policy()

    print("-" * 55)


def calculate_region_totals(
    collections: list[list[float]]
) -> tuple[list[float], list[float]]:
    row_totals: list[float] = []
    column_totals: list[float] = []

    for row in collections:
        row_totals.append(sum(row))

    if collections:
        for column in range(len(collections[0])):
            column_total: float = 0.0

            for row in collections:
                column_total += row[column]

            column_totals.append(column_total)

    return row_totals, column_totals