
from datetime import date

from main import (
    Order,
    TODAY,
    create_orders,
    valid_amount,
    valid_pincode,
    stock_available,
    coupon_not_expired,
    payment_allowed,
    and_,
    or_,
    negate,
    calculate_tax,
    calculate_payable,
    find_order_by_id,
    tax_calculators,
)


def run_tests():
    orders = create_orders()

    assert len(orders) == 10

    # Individual validation rules
    assert valid_amount(orders[0])
    assert not valid_amount(orders[1])

    assert valid_pincode(orders[0])
    assert not valid_pincode(orders[2])

    assert stock_available(orders[0])
    assert not stock_available(orders[3])

    assert coupon_not_expired(orders[0])
    assert not coupon_not_expired(orders[4])

    assert payment_allowed(orders[0])
    assert not payment_allowed(orders[5])

    # Rule combinators
    all_rules = and_(
        valid_amount,
        valid_pincode,
        stock_available,
        coupon_not_expired,
        payment_allowed,
    )

    valid_orders = list(filter(all_rules, orders))
    assert len(valid_orders) == 4

    amount_or_stock = or_(valid_amount, stock_available)
    assert amount_or_stock(orders[1])

    invalid_amount = negate(valid_amount)
    assert invalid_amount(orders[1])

    # Tax calculations
    assert calculate_tax(1000, 0.05, "Tamil Nadu") == 50
    assert tax_calculators["Maharashtra"](1000) == 80
    assert tax_calculators["Karnataka"](1000) == 100

    # Payable values
    payable_values = list(map(calculate_payable, valid_orders))
    assert payable_values == [1260, 864, 1650, 630]

    assert sum(payable_values) == 4404

    # Safe lookup
    found = find_order_by_id(orders, "O1008")
    missing = find_order_by_id(orders, "O9999")

    assert found is not None
    assert found.order_id == "O1008"
    assert missing is None

    print("All Set 1 tests passed.")
    print(f"Input orders: {len(orders)}")
    print(f"Valid orders: {len(valid_orders)}")
    print(f"Rejected orders: {len(orders) - len(valid_orders)}")
    print(f"Total payable: Rs.{sum(payable_values):.2f}")
    print("Safe lookup tests passed.")


if __name__ == "__main__":
    run_tests()
