
import csv
from collections import Counter, defaultdict
from datetime import date
from itertools import groupby
from statistics import mean
from pathlib import Path


BASE_DIR = Path(__file__).parent
INPUT_FILE = BASE_DIR / "sales_data.csv"


class DataQualityError(Exception):
    pass


SAMPLE_DATA = [
    ["O100", "C001", "Asha", "South", "Chennai", "2026-01-05", "Electronics", 1, 1000],
    ["O100", "C001", "Asha", "South", "Chennai", "2026-01-05", "Books", 2, 200],
    ["O101", "C002", "Ravi", "South", "Bengaluru", "2026-01-15", "Electronics", 1, 1500],
    ["O102", "C001", "Asha", "South", "Chennai", "2026-02-02", "Grocery", 5, 100],
    ["O103", "C003", "Meena", "West", "Mumbai", "2026-02-10", "Books", 3, 200],
    ["O104", "C004", "Kiran", "West", "Pune", "2026-02-18", "Electronics", 1, 2000],
    ["O105", "C002", "Ravi", "South", "Bengaluru", "2026-03-03", "Grocery", 2, 150],
    ["O106", "C005", "John", "North", "Delhi", "2026-03-12", "Books", 1, 500],
    ["O107", "C001", "Asha", "South", "Chennai", "2026-03-20", "Electronics", 1, 500],
    ["O108", "C006", "Sara", "North", "Delhi", "2026-03-25", "Grocery", 4, 100],
    ["O109", "C004", "Kiran", "West", "Pune", "2026-03-28", "Books", 2, ""],
    ["O110", "C002", "Ravi", "South", "Bengaluru", "2026-04-01", "Electronics", 1, 1000]
]


def create_sample_csv():
    headers = [
        "order_id",
        "customer_id",
        "customer_name",
        "region",
        "city",
        "order_date",
        "category",
        "quantity",
        "unit_price"
    ]

    with open(INPUT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(headers)
        writer.writerows(SAMPLE_DATA)


def load_sales():
    valid_records = []
    rejected_records = []

    with open(INPUT_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for line_number, row in enumerate(reader, start=2):
            try:
                if not row["unit_price"].strip():
                    raise DataQualityError(
                        f"Missing unit price at line {line_number}"
                    )

                quantity = int(row["quantity"])
                price = float(row["unit_price"])

                if quantity <= 0 or price < 0:
                    raise DataQualityError(
                        f"Invalid quantity or price at line {line_number}"
                    )

                record = {
                    "order_id": row["order_id"],
                    "customer_id": row["customer_id"],
                    "customer_name": row["customer_name"],
                    "region": row["region"],
                    "city": row["city"],
                    "order_date": date.fromisoformat(row["order_date"]),
                    "category": row["category"],
                    "quantity": quantity,
                    "unit_price": price,
                    "revenue": quantity * price
                }

                valid_records.append(record)

            except (ValueError, KeyError) as error:
                data_error = DataQualityError(
                    f"Invalid sales record at line {line_number}: {error}"
                )
                rejected_records.append(str(data_error))
                print(f"Rejected: {data_error}")

            except DataQualityError as error:
                rejected_records.append(str(error))
                print(f"Rejected: {error}")

    return valid_records, rejected_records


def revenue_per_category(records):
    categories = {record["category"] for record in records}

    return {
        category: sum(
            record["revenue"]
            for record in records
            if record["category"] == category
        )
        for category in sorted(categories)
    }


def top_n_customers(records, n=3):
    customer_totals = defaultdict(float)

    for record in records:
        customer_totals[record["customer_name"]] += record["revenue"]

    return sorted(
        customer_totals.items(),
        key=lambda item: (-item[1], item[0])
    )[:n]


def partition_orders(records, threshold=1000):
    order_totals = defaultdict(float)

    for record in records:
        order_totals[record["order_id"]] += record["revenue"]

    high_value = {
        order_id: total
        for order_id, total in order_totals.items()
        if total >= threshold
    }

    low_value = {
        order_id: total
        for order_id, total in order_totals.items()
        if total < threshold
    }

    return high_value, low_value


def month_wise_sales(records):
    sorted_records = sorted(
        records,
        key=lambda record: record["order_date"].strftime("%Y-%m")
    )

    return {
        month: sum(record["revenue"] for record in group)
        for month, group in groupby(
            sorted_records,
            key=lambda record: record["order_date"].strftime("%Y-%m")
        )
    }


def repeat_customers(records):
    customer_orders = defaultdict(set)

    for record in records:
        customer_orders[record["customer_name"]].add(
            record["order_id"]
        )

    return {
        customer: len(orders)
        for customer, orders in customer_orders.items()
        if len(orders) > 1
    }


def average_basket(records):
    order_totals = defaultdict(float)

    for record in records:
        order_totals[record["order_id"]] += record["revenue"]

    return mean(order_totals.values())


def regional_city_order_counts(records):
    region_city_orders = defaultdict(lambda: defaultdict(set))

    for record in records:
        region_city_orders[record["region"]][record["city"]].add(
            record["order_id"]
        )

    return {
        region: {
            city: len(order_ids)
            for city, order_ids in cities.items()
        }
        for region, cities in region_city_orders.items()
    }


def demonstrate_counter(records):
    category_counts = Counter(
        record["category"] for record in records
    )

    print("\nCATEGORY ITEM COUNTS")

    for category, count in sorted(category_counts.items()):
        print(f"{category}: {count}")


def demonstrate_generator_expression(records):
    total_revenue = sum(
        record["revenue"] for record in records
    )

    print("\nTOTAL REVENUE")
    print(f"Rs.{total_revenue:,.2f}")


def display_results(records, rejected):
    print("\nSALES DATA QUALITY")
    print(f"Input records: {len(SAMPLE_DATA)}")
    print(f"Valid records: {len(records)}")
    print(f"Rejected records: {len(rejected)}")

    print("\nREVENUE PER CATEGORY")

    for category, revenue in revenue_per_category(records).items():
        print(f"{category}: Rs.{revenue:,.2f}")

    print("\nTOP 3 CUSTOMERS")

    for customer, revenue in top_n_customers(records):
        print(f"{customer}: Rs.{revenue:,.2f}")

    high, low = partition_orders(records)

    print("\nHIGH VALUE ORDERS (Rs.1000 AND ABOVE)")

    for order_id, amount in sorted(high.items()):
        print(f"{order_id}: Rs.{amount:,.2f}")

    print("\nLOW VALUE ORDERS (BELOW Rs.1000)")

    for order_id, amount in sorted(low.items()):
        print(f"{order_id}: Rs.{amount:,.2f}")

    print("\nMONTH-WISE SALES")

    for month, revenue in month_wise_sales(records).items():
        print(f"{month}: Rs.{revenue:,.2f}")

    print("\nREPEAT CUSTOMERS")

    for customer, count in sorted(repeat_customers(records).items()):
        print(f"{customer}: {count} orders")

    print("\nAVERAGE BASKET VALUE")
    print(f"Rs.{average_basket(records):,.2f}")

    print("\nAVERAGE ORDER VALUE")
    order_totals = defaultdict(float)

    for record in records:
        order_totals[record["order_id"]] += record["revenue"]

    print(f"Rs.{mean(order_totals.values()):,.2f}")

    print("\nREGION → CITY → ORDER COUNT")

    for region, cities in regional_city_order_counts(records).items():
        print(f"{region}: {cities}")

    demonstrate_counter(records)
    demonstrate_generator_expression(records)


def main():
    create_sample_csv()

    print("SALES ANALYTICS AND SQL RECONCILIATION")

    records, rejected = load_sales()

    display_results(records, rejected)


if __name__ == "__main__":
    main()
