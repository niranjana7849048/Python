```python
from abc import ABC, abstractmethod
from enum import Enum


class VisitType(Enum):
    OUTPATIENT = "Outpatient"
    INPATIENT = "Inpatient"
    EMERGENCY = "Emergency"


class Patient:
    def __init__(self, patient_id: str, name: str):
        if not patient_id.strip():
            raise ValueError("Patient ID cannot be empty.")
        if not name.strip():
            raise ValueError("Patient name cannot be empty.")

        self.patient_id = patient_id
        self.name = name


class Doctor:
    def __init__(self, doctor_id: str, name: str, department: str):
        if not doctor_id.strip():
            raise ValueError("Doctor ID cannot be empty.")
        if not name.strip():
            raise ValueError("Doctor name cannot be empty.")
        if not department.strip():
            raise ValueError("Department cannot be empty.")

        self.doctor_id = doctor_id
        self.name = name
        self.department = department


class Visit(ABC):
    def __init__(
        self,
        visit_id: str,
        patient: Patient,
        doctor: Doctor,
        visit_type: VisitType
    ):
        if not visit_id.strip():
            raise ValueError("Visit ID cannot be empty.")

        self.visit_id = visit_id
        self.__patient = patient
        self.__doctor = doctor
        self.visit_type = visit_type

    @property
    def patient_id(self) -> str:
        """Read-only patient identifier."""
        return self.__patient.patient_id

    @property
    def patient(self) -> Patient:
        return self.__patient

    @property
    def doctor(self) -> Doctor:
        return self.__doctor

    @abstractmethod
    def calculate_bill(self) -> float:
        pass

    def display_visit(self):
        print(
            f"{self.visit_id:<8} "
            f"{self.patient.name:<12} "
            f"{self.doctor