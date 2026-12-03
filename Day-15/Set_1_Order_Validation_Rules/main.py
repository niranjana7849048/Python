
from dataclasses import dataclass
from datetime import date
from functools import partial, reduce
from typing import Callable


TODAY = date(2026, 12, 3)

ALLOWED_PAYMENT_MODES = {"UPI", "CARD", "NETBANKING", "CASH"}

STATE_TAX_RATES = {
    "Tamil Nadu": 0.05,
    "Maharashtra": 0.08,
    "Karnataka": 0.10,
}


@dataclass
class Order:
    order_id: str
    customer: str
    amount: float
    pincode: str
    stock_available: bool
    coupon_expiry: date
    payment_mode: str
    state: str

    def __str__(self):
        return (
            f"{self.order_id} | {self.customer:<10} | "
            f"Rs.{self.amount:>8.2f} | {self.payment_mode:<12} | "
            f"{self.state}"
        )


def valid_amount(order: Order) -> bool:
    return order.amount > 0


def valid_pincode(order: Order) -> bool:
    return order.pincode.isdigit() and len(order.pincode) == 6


def stock_available(order: Order) -> bool:
    return order.stock_available


def coupon_not_expired(order: Order) -> bool:
    return order.coupon_expiry >= TODAY


def payment_allowed(order: Order) -> bool:
    return order.payment_mode.upper() in ALLOWED_PAYMENT_MODES


def and_(*rules: Callable[[Order], bool]):
    def combined(order: Order) -> bool:
        return all(rule(order) for rule in rules)

    return combined


def or_(*rules: Callable[[Order], bool]):
    def combined(order: Order) -> bool:
        return any(rule(order) for rule in rules)

    return combined


def negate(rule: Callable[[Order], bool]):
    def negated(order: Order) -> bool:
        return not rule(order)

    return negated


def create_orders() -> list[Order]:
    return [
        Order("O1001", "Asha", 1200, "600001", True,
              date(2026, 12, 10), "UPI", "Tamil Nadu"),
        Order("O1002", "Ravi", 0, "600002", True,
              date(2026, 12, 15), "CARD", "Tamil Nadu"),
        Order("O1003", "Meena", 950, "6000A3", True,
              date(2026, 12, 15), "UPI", "Tamil Nadu"),
        Order("O1004", "Kiran", 700, "560001", False,
              date(2026, 12, 15), "CARD", "Karnataka"),
        Order("O1005", "John", 1800, "400001", True,
              date(2026, 11, 30), "CARD", "Maharashtra"),
        Order("O1006", "Priya", 2200, "600004", True,
              date(2026, 12, 20), "CRYPTO", "Tamil Nadu"),
        Order("O1007", "Arun", 800, "400002", True,
              date(2026, 12, 12), "CARD", "Maharashtra"),
        Order("O1008", "Divya", 1500, "560002", True,
              date(2026, 12, 18), "NETBANKING", "Karnataka"),
        Order("O1009", "Sara", 600, "600005", True,
              date(2026, 12, 3), "CASH", "Tamil Nadu"),
        Order("O1010", "Vijay", 2500, "560003", True,
              date(2026, 12, 2), "UPI", "Karnataka"),
    ]


def calculate_tax(amount: float, rate: float, state: str) -> float:
    return amount * rate


# Build state-specific calculators from one function.
tax_calculators = {
    "Tamil Nadu": partial(calculate_tax, rate=0.05, state="Tamil Nadu"),
    "Maharashtra": partial(calculate_tax, rate=0.08, state="Maharashtra"),
    "Karnataka": partial(calculate_tax, rate=0.10, state="Karnataka"),
}


def calculate_payable(order: Order) -> float:
    tax_calculator = tax_calculators.get(order.state)

    if tax_calculator is None:
        raise ValueError(f"No tax calculator for {order.state}")

    return order.amount + tax_calculator(order.amount)


def find_order_by_id(
    orders: list[Order], order_id: str
) -> Order | None:
    for order in orders:
        if order.order_id == order_id:
            return order

    return None


def main():
    orders = create_orders()

    print("STEP 1 - ALL ORDERS")
    for order in orders:
        print(order)

    validation_rules = and_(
        valid_amount,
        valid_pincode,
        stock_available,
        coupon_not_expired,
        payment_allowed,
    )

    valid_orders = list(filter(validation_rules, orders))

    print("\nSTEP 2 - VALID ORDERS")
    for order in valid_orders:
        print(order)

    print(f"Valid orders: {len(valid_orders)}")
    print(f"Rejected orders: {len(orders) - len(valid_orders)}")

    print("\nSTEP 3 - COMBINATOR DEMONSTRATION")
    amount_or_stock_rule = or_(valid_amount, stock_available)
    invalid_amount_rule = negate(valid_amount)

    print(
        "O1002: amount OR stock:",
        amount_or_stock_rule(orders[1]),
    )
    print(
        "O1002: amount is invalid:",
        invalid_amount_rule(orders[1]),
    )

    print("\nSTEP 4 - MAP AND REDUCE")

    payable_values = list(map(calculate_payable, valid_orders))

    for order, payable in zip(valid_orders, payable_values):
        print(f"{order.order_id}: Rs.{payable:.2f}")

    total_payable = reduce(
        lambda total, value: total + value,
        payable_values,
        0.0,
    )

    highest_order_value = reduce(
        lambda highest, order: (
            order if order.amount > highest.amount else highest
        ),
        valid_orders,
    )

    print(f"Total payable: Rs.{total_payable:.2f}")
    print(
        f"Highest order value: {highest_order_value.order_id} "
        f"(Rs.{highest_order_value.amount:.2f})"
    )

    print("\nSTEP 5 - PARTIAL TAX CALCULATORS")
    for state, calculator in tax_calculators.items():
        print(f"{state}: Rs.{calculator(1000):.2f} tax on Rs.1000")

    print("\nSTEP 6 - SAFE ORDER LOOKUP")

    if order := find_order_by_id(orders, "O1008"):
        print(f"Found: {order}")
    else:
        print("Order not found")

    if order := find_order_by_id(orders, "O9999"):
        print(f"Found: {order}")
    else:
        print("Order O9999 not found")


if __name__ == "__main__":
    main()
