
from main import (
    average_basket,
    create_sample_csv,
    load_sales,
    month_wise_sales,
    partition_orders,
    regional_city_order_counts,
    repeat_customers,
    revenue_per_category,
    top_n_customers
)


def load_test_data():
    create_sample_csv()
    records, rejected = load_sales()
    return records, rejected


def test_data_quality():
    records, rejected = load_test_data()

    assert len(records) == 11
    assert len(rejected) == 1
    assert "Missing unit price" in rejected[0]

    print("Data quality and pipeline continuation test passed")


def test_revenue_per_category():
    records, _ = load_test_data()

    result = revenue_per_category(records)

    assert result == {
        "Books": 1500,
        "Electronics": 6000,
        "Grocery": 1200
    }

    print("Revenue per category test passed")


def test_top_customers():
    records, _ = load_test_data()

    result = top_n_customers(records, 3)

    assert result == [
        ("Ravi", 2800),
        ("Kiran", 2000),
        ("Asha", 1400)
    ]

    print("Top-N customers test passed")


def test_order_partition():
    records, _ = load_test_data()

    high, low = partition_orders(records)

    assert len(high) == 4
    assert len(low) == 6

    assert high["O104"] == 2000
    assert high["O110"] == 1000
    assert low["O102"] == 500

    print("High and low value order partition test passed")


def test_month_wise_sales():
    records, _ = load_test_data()

    result = month_wise_sales(records)

    assert result == {
        "2026-01": 2900,
        "2026-02": 3100,
        "2026-03": 2100,
        "2026-04": 1000
    }

    print("Month-wise sales test passed")


def test_repeat_customers():
    records, _ = load_test_data()

    result = repeat_customers(records)

    assert result == {
        "Asha": 3,
        "Ravi": 3
    }

    print("Repeat customer test passed")


def test_average_basket():
    records, _ = load_test_data()

    assert average_basket(records) == 910

    print("Average basket test passed")


def test_regional_grouping():
    records, _ = load_test_data()

    result = regional_city_order_counts(records)

    assert result == {
        "South": {
            "Chennai": 3,
            "Bengaluru": 3
        },
        "West": {
            "Mumbai": 1,
            "Pune": 1
        },
        "North": {
            "Delhi": 2
        }
    }

    print("Nested regional grouping test passed")


def run_tests():
    print("RUNNING SALES ANALYTICS TESTS\n")

    test_data_quality()
    test_revenue_per_category()
    test_top_customers()
    test_order_partition()
    test_month_wise_sales()
    test_repeat_customers()
    test_average_basket()
    test_regional_grouping()

    print("\nAll tests passed")


if __name__ == "__main__":
    run_tests()
