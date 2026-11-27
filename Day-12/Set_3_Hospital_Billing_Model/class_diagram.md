classDiagram
    class VisitType {
        <<enumeration>>
        OUTPATIENT
        INPATIENT
        EMERGENCY
    }

    class Patient {
        +patient_id
        +name
    }

    class Doctor {
        +doctor_id
        +name
        +department
    }

    class Visit {
        <<abstract>>
        -patient
        -doctor
        +visit_id
        +visit_type
        +patient_id
        +calculate_bill()* float
        +display_visit()
    }

    class OutPatientVisit {
        +consultation_fee
        +lab_fee
        +calculate_bill() float
    }

    class InPatientVisit {
        +number_of_days
        +daily_charge
        +doctor_fee
        +calculate_bill() float
    }

    class EmergencyVisit {
        +base_fee
        +treatment_cost
        +surcharge_percentage
        +calculate_bill() float
    }

    class VisitReport {
        +print_summary(visits)
    }

    class DepartmentBilling {
        +calculate_department_totals()
        +print_department_report()
    }

    Visit <|-- OutPatientVisit
    Visit <|-- InPatientVisit
    Visit <|-- EmergencyVisit

    Visit *-- Patient : contains
    Visit *-- Doctor : contains
    Visit --> VisitType : uses

    VisitReport --> Visit : processes
    DepartmentBilling ..> VisitReport : separate report