from main import (
    Patient,
    Doctor,
    OutPatientVisit,
    InPatientVisit,
    EmergencyVisit,
    VisitReport,
    print_department_report
)


def run_hospital_billing():
    # Create patient objects
    patient1 = Patient("P101", "Arun")
    patient2 = Patient("P102", "Bala")
    patient3 = Patient("P103", "Charan")
    patient4 = Patient("P104", "Deepa")
    patient5 = Patient("P105", "Eshan")
    patient6 = Patient("P106", "Farah")

    # Create doctor objects
    cardiologist = Doctor("D01", "Dr. Meena", "Cardiology")
    orthopedist = Doctor("D02", "Dr. Ravi", "Orthopedics")
    emergency_doctor = Doctor("D03", "Dr. Kumar", "Emergency")

    # Create different visit objects
    visits = [
        OutPatientVisit(
            "V001", patient1, cardiologist, 800, 1200
        ),
        InPatientVisit(
            "V002", patient2, orthopedist, 3, 3500, 1500
        ),
        EmergencyVisit(
            "V003", patient3, emergency_doctor, 2000, 8000
        ),
        OutPatientVisit(
            "V004", patient4, cardiologist, 800, 500
        ),
        InPatientVisit(
            "V005", patient5, orthopedist, 2, 3500, 1500
        ),
        EmergencyVisit(
            "V006", patient6, emergency_doctor, 2000, 4000
        )
    ]

    VisitReport.print_summary(visits)
    print_department_report()

    # Read-only patient ID demonstration
    print("\nREAD-ONLY PROPERTY TEST")
    print("Patient ID:", visits[0].patient_id)

    try:
        visits[0].patient_id = "P999"
    except AttributeError:
        print("Patient ID cannot be modified directly.")


if __name__ == "__main__":
    run_hospital_billing()