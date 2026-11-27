from abc import ABC, abstractmethod
from enum import Enum


class VehicleType(Enum):
    CAR = "Car"
    BIKE = "Bike"
    VAN = "Van"


class Vehicle(ABC):
    def __init__(self, registration_number: str, mileage: float) -> None:
        self.registration_number = registration_number
        self.mileage = mileage

    @property
    def registration_number(self) -> str:
        return self.__registration_number

    @registration_number.setter
    def registration_number(self, value: str) -> None:
        if not value.strip():
            raise ValueError("Registration number cannot be empty.")
        self.__registration_number = value.strip()

    @property
    def mileage(self) -> float:
        return self.__mileage

    @mileage.setter
    def mileage(self, value: float) -> None:
        if value < 0:
            raise ValueError("Mileage cannot be negative.")
        self.__mileage = value

    @property
    @abstractmethod
    def vehicle_type(self) -> VehicleType:
        pass

    @abstractmethod
    def daily_rate(self) -> float:
        pass

    @abstractmethod
    def late_fee(self, days: int) -> float:
        pass


class Car(Vehicle):
    @property
    def vehicle_type(self) -> VehicleType:
        return VehicleType.CAR

    def daily_rate(self) -> float:
        return 2500.0

    def late_fee(self, days: int) -> float:
        return max(0, days) * 500.0


class Bike(Vehicle):
    @property
    def vehicle_type(self) -> VehicleType:
        return VehicleType.BIKE

    def daily_rate(self) -> float:
        return 800.0

    def late_fee(self, days: int) -> float:
        return max(0, days) * 150.0


class Van(Vehicle):
    @property
    def vehicle_type(self) -> VehicleType:
        return VehicleType.VAN

    def daily_rate(self) -> float:
        return 4000.0

    def late_fee(self, days: int) -> float:
        return max(0, days) * 800.0


class Customer:
    def __init__(self, customer_id: int, name: str) -> None:
        if not name.strip():
            raise ValueError("Customer name cannot be empty.")

        self.customer_id = customer_id
        self.name = name.strip()


class Rental:
    def __init__(
        self,
        rental_id: int,
        vehicle: Vehicle,
        customer: Customer,
        rental_days: int,
        late_days: int = 0
    ) -> None:
        if rental_days <= 0:
            raise ValueError("Rental days must be greater than zero.")

        if late_days < 0:
            raise ValueError("Late days cannot be negative.")

        self.rental_id = rental_id
        self.vehicle = vehicle
        self.customer = customer
        self.rental_days = rental_days
        self.late_days = late_days


class BillingService:
    @staticmethod
    def calculate_amount(rental: Rental) -> float:
        rental_charge: float = (
            rental.vehicle.daily_rate() * rental.rental_days
        )

        late_charge: float = rental.vehicle.late_fee(rental.late_days)

        return rental_charge + late_charge


class RentalReport:
    @staticmethod
    def print_report(rentals: list[Rental]) -> None:
        print("\nVEHICLE RENTAL REPORT")
        print("-" * 90)
        print(
            f"{'ID':<6}{'Customer':<15}{'Vehicle':<12}"
            f"{'Registration':<16}{'Days':<8}{'Late':<8}{'Amount':>12}"
        )
        print("-" * 90)

        total_revenue: float = 0.0

        for rental in rentals:
            amount: float = BillingService.calculate_amount(rental)
            total_revenue += amount

            print(
                f"{rental.rental_id:<6}"
                f"{rental.customer.name:<15}"
                f"{rental.vehicle.vehicle_type.value:<12}"
                f"{rental.vehicle.registration_number:<16}"
                f"{rental.rental_days:<8}"
                f"{rental.late_days:<8}"
                f"{amount:>12.2f}"
            )

        print("-" * 90)
        print(f"Total rentals: {len(rentals)}")
        print(f"Total revenue: {total_revenue:.2f}")