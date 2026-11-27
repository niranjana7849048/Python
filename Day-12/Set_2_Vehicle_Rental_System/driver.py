from main import (
    Car,
    Bike,
    Van,
    Customer,
    Rental,
    RentalReport
)


customers: list[Customer] = [
    Customer(101, "Arun"),
    Customer(102, "Bala"),
    Customer(103, "Charan"),
    Customer(104, "Deepa"),
    Customer(105, "Eshan"),
    Customer(106, "Farah")
]


rentals: list[Rental] = [
    Rental(1, Car("TN01AB1234", 15000), customers[0], 3, 1),
    Rental(2, Bike("TN02CD5678", 8000), customers[1], 2, 0),
    Rental(3, Van("TN03EF9012", 22000), customers[2], 4, 2),
    Rental(4, Car("TN04GH3456", 12000), customers[3], 1, 0),
    Rental(5, Bike("TN05IJ7890", 5000), customers[4], 5, 1),
    Rental(6, Van("TN06KL2345", 30000), customers[5], 2, 1)
]


RentalReport.print_report(rentals)