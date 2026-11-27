# Set 1 – Insurance Policy Hierarchy
## UML Class Diagram

classDiagram
    class PolicyStatus {
        <<enumeration>>
        DRAFT
        ACTIVE
        LAPSED
        CANCELLED
    }

    class Policy {
        <<abstract>>
        -str __policy_number
        +str customer_name
        +PolicyStatus status
        +policy_number str
        +calculate_premium() float*
        +display_policy() void
    }

    class MotorPolicy {
        +float vehicle_value
        +calculate_premium() float
    }

    class HealthPolicy {
        +int age
        +float coverage_amount
        +calculate_premium() float
    }

    class TravelPolicy {
        +int travel_days
        +float coverage_amount
        +calculate_premium() float
    }

    class HomePolicy {
        +float property_value
        +calculate_premium() float
    }

    Policy <|-- MotorPolicy
    Policy <|-- HealthPolicy
    Policy <|-- TravelPolicy
    Policy <|-- HomePolicy
    Policy --> PolicyStatus