# Set 2 – Vehicle Rental System
## OOP Concepts and Design Notes

### 1. Enum

`VehicleType` defines three vehicle categories:

- CAR
- BIKE
- VAN

This provides a fixed set of vehicle types.

### 2. Abstract Base Class

`Vehicle` is an abstract class containing:

- `daily_rate()`
- `late_fee(days)`

Each subclass implements these methods according to its own pricing rules.

### 3. Inheritance

`Car`, `Bike` and `Van` inherit from `Vehicle`.

| Vehicle | Daily Rate | Late Fee per Day |
|---|---:|---:|
| Car | 2,500 | 500 |
| Bike | 800 | 150 |
| Van | 4,000 | 800 |

### 4. Encapsulation

Registration number and mileage use double-underscore private attributes:

- `__registration_number`
- `__mileage`

Properties validate values before updating them.

Example:

```python
vehicle.mileage = -100
```

Expected result: `ValueError`.

### 5. Composition – HAS-A Relationship

A `Rental` object contains:

- One `Vehicle` object.
- One `Customer` object.

A rental has a vehicle and a customer. Neither needs to inherit from Rental.

### 6. Polymorphism

Each vehicle implements its own `daily_rate()` and `late_fee()` methods.

The billing service calls these methods without checking whether the vehicle is a car, bike or van.

```python
rental.vehicle.daily_rate()
rental.vehicle.late_fee(rental.late_days)
```

The correct implementation executes according to the actual vehicle object.

### 7. Composition versus Inheritance

**Inheritance:** Represents an IS-A relationship.

- Car is a Vehicle.
- Bike is a Vehicle.
- Van is a Vehicle.

**Composition:** Represents a HAS-A relationship.

- Rental has a Vehicle.
- Rental has a Customer.

Making `Rental` inherit from `Vehicle` would be incorrect because a rental is not a type of vehicle.

### 8. Refactoring the God Class

A God class performs too many unrelated responsibilities.

For example, a single `RentalManager` class might:
- Register customers.
- Manage vehicles.
- Calculate rental charges.
- Calculate late fees.
- Print reports.

This creates tightly coupled code that is difficult to maintain.

The solution separates responsibilities:

| Class | Responsibility |
|---|---|
| `Vehicle` and subclasses | Vehicle information and pricing rules |
| `Customer` | Customer information |
| `Rental` | Rental details and object relationships |
| `BillingService` | Calculate rental amount |
| `RentalReport` | Display rental report and revenue |

This follows the **Single Responsibility Principle (SRP)**: each class should have one primary responsibility.

### 9. Execution

```powershell
python driver.py
```

### Conclusion

This project demonstrates enums, abstract classes, inheritance, encapsulation, polymorphism and composition through a vehicle rental application.
