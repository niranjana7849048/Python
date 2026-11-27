# Set 2 – Vehicle Rental System
## UML Class Diagram

classDiagram
    class VehicleType {
        <<enumeration>>
        CAR
        BIKE
        VAN
    }

    class Vehicle {
        <<abstract>>
        -str __registration_number
        -float __mileage
        +registration_number str
        +mileage float
        +vehicle_type VehicleType*
        +daily_rate() float*
        +late_fee(days) float*
    }

    class Car {
        +vehicle_type VehicleType
        +daily_rate() float
        +late_fee(days) float
    }

    class Bike {
        +vehicle_type VehicleType
        +daily_rate() float
        +late_fee(days) float
    }

    class Van {
        +vehicle_type VehicleType
        +daily_rate() float
        +late_fee(days) float
    }

    class Customer {
        +int customer_id
        +str name
    }

    class Rental {
        +int rental_id
        +Vehicle vehicle
        +Customer customer
        +int rental_days
        +int late_days
    }

    class BillingService {
        +calculate_amount(rental) float
    }

    class RentalReport {
        +print_report(rentals) void
    }

    Vehicle <|-- Car
    Vehicle <|-- Bike
    Vehicle <|-- Van
    Vehicle --> VehicleType
    Rental --> Vehicle : has a
    Rental --> Customer : has a
    BillingService ..> Rental : calculates
    RentalReport ..> BillingService : uses