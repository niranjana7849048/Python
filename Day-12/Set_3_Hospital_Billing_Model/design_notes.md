# Hospital Billing Model – Design Notes

## 1. Enums

`VisitType` defines the available visit categories:

- `OUTPATIENT`
- `INPATIENT`
- `EMERGENCY`

Using an Enum avoids inconsistent string values and makes visit categories easier to manage.

## 2. Abstract Base Class

`Visit` is an abstract base class.

It defines the common structure shared by all hospital visits:

- Visit ID
- Patient object
- Doctor object
- Visit type
- Abstract `calculate_bill()` method

Each subclass implements its own billing calculation.

## 3. Inheritance

Three classes inherit from `Visit`:

| Class | Billing rule |
|---|---|
| `OutPatientVisit` | Consultation fee + lab fee |
| `InPatientVisit` | Daily charge × number of days + doctor fee |
| `EmergencyVisit` | (Base fee + treatment cost) + surcharge |

This avoids repeating common visit information in every class.

## 4. Polymorphism

The `VisitReport.print_summary()` method accepts a list of `Visit` objects.

It uses one loop to call:

```python
for visit in visits:
    visit.display_visit()
    total_revenue += visit.calculate_bill()
```

Python selects the correct `calculate_bill()` implementation based on the actual object type.

The reporting code does not need separate conditions for outpatient, inpatient, and emergency visits.

## 5. Encapsulation

The patient object is stored internally in `Visit`:

```python
self.__patient = patient
```

The patient identifier is exposed through a read-only property:

```python
@property
def patient_id(self):
    return self.__patient.patient_id
```

There is no setter, so assigning a new value to `visit.patient_id` raises an `AttributeError`.

## 6. Composition

A visit contains a Patient object and a Doctor object.

```python
Visit(
    visit_id,
    patient,
    doctor,
    visit_type
)
```

This is a HAS-A relationship:

- A Visit has a Patient.
- A Visit has a Doctor.

Patient and Doctor are separate entities. They are not types of visits.

## 7. Nested Lists

Department billing data is represented using a nested list:

```python
monthly_totals = [
    [20000, 22000, 18000],
    [15000, 17000, 16000],
    [12000, 14000, 13000]
]
```

Each row represents a department, and each column represents a month.

The program calculates:

- Department-wise totals using row sums.
- Month-wise totals using column accumulation.
- Overall billing total.

## 8. Why Incorrect Inheritance Should Be Avoided

An incorrect design might look like this:

```python
class Patient(Visit):
    pass

class Doctor(Visit):
    pass
```

This is incorrect because a Patient is not a type of Visit, and a Doctor is not a type of Visit.

It creates an IS-A relationship where none exists.

The correct design uses composition:

```python
class Visit:
    def __init__(self, patient, doctor):
        self.__patient = patient
        self.__doctor = doctor
```

This represents the actual relationship between the objects.

## 9. Separation of Responsibilities

| Class | Responsibility |
|---|---|
| `Patient` | Stores patient details |
| `Doctor` | Stores doctor details |
| `Visit` | Defines common visit structure |
| `OutPatientVisit` | Calculates outpatient bills |
| `InPatientVisit` | Calculates inpatient bills |
| `EmergencyVisit` | Calculates emergency bills |
| `VisitReport` | Displays visit bills and total revenue |

This separation makes the model easier to maintain and extend.

## 10. Concepts Demonstrated

- Lists: Store multiple visit objects.
- Nested Lists: Store department-wise monthly billing.
- Enum: Define visit categories.
- Classes and Objects: Model patients, doctors, and visits.
- Encapsulation: Protect the patient reference and expose a read-only identifier.
- Inheritance: Reuse common visit structure.
- Polymorphism: Execute different billing formulas through one common method.
- Abstract Base Class: Enforce implementation of `calculate_bill()`.
- Composition: Connect visits with patients and doctors.
```