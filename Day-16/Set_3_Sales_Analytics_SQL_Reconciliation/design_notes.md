
# Design Notes – Set 3
## Sales Analytics and SQL Reconciliation

### 1. Business Requirement

The retail analyst needs sales analytics that can be compared with the SQL Server RetailSales report.

The Python program calculates:

1. Revenue per category.
2. Top-N customers.
3. High and low value orders.
4. Month-wise sales.
5. Repeat customers.
6. Average basket value.

It also calculates average order value and regional city-level order counts.

### 2. Data Quality Handling

The custom exception `DataQualityError` represents invalid sales records.

The program raises this exception when a unit price is missing.

The exception is caught during record processing. The invalid row is rejected, and processing continues for valid rows.

The sample file contains 12 records:

- 11 valid records.
- 1 rejected record.

The rejected record is order O109 because its unit price is missing.

### 3. Functional Data Processing

#### Revenue per category

A dictionary comprehension calculates total revenue for each category.

Revenue is calculated as:

    quantity * unit_price

#### Top-N customers

A `defaultdict(float)` accumulates customer revenue.

`sorted()` and a lambda expression arrange customers by descending revenue.

#### High and low value orders

Order-level totals are calculated first.

Orders with a total of Rs.1,000 or above are classified as high-value orders.

The remaining orders are classified as low-value orders.

#### Month-wise sales

Records are sorted by year and month.

`itertools.groupby()` groups records belonging to the same month.

#### Repeat customers

A `defaultdict(set)` stores unique order IDs for each customer.

Customers with more than one distinct order are classified as repeat customers.

#### Average basket

Order-level totals are calculated, and `statistics.mean()` computes the average basket value.

### 4. Generator Expressions and Counter

A generator expression calculates total revenue without creating an additional list:

    sum(record["revenue"] for record in records)

`Counter` calculates the number of sales line items in each category.

### 5. Multi-Level Grouping

The program groups orders by:

    Region → City → Order Count

A nested `defaultdict` stores unique order IDs by region and city.

Nested dictionary comprehensions produce the final summary.

### 6. Python and SQL Reconciliation

The following SQL queries use the same valid sales rows as the Python pipeline.

The invalid O109 row must be excluded from both sides of the comparison.

#### Revenue per category

    SELECT
        category,
        SUM(quantity * unit_price) AS revenue
    FROM Sales
    WHERE unit_price IS NOT NULL
    GROUP BY category;

#### Top-N customers

    SELECT TOP 3
        customer_name,
        SUM(quantity * unit_price) AS revenue
    FROM Sales
    WHERE unit_price IS NOT NULL
    GROUP BY customer_name
    ORDER BY revenue DESC;

#### High and low value orders

    SELECT
        order_id,
        SUM(quantity * unit_price) AS order_total,
        CASE
            WHEN SUM(quantity * unit_price) >= 1000
            THEN 'High'
            ELSE 'Low'
        END AS order_type
    FROM Sales
    WHERE unit_price IS NOT NULL
    GROUP BY order_id;

#### Month-wise sales

    SELECT
        FORMAT(order_date, 'yyyy-MM') AS sales_month,
        SUM(quantity * unit_price) AS revenue
    FROM Sales
    WHERE unit_price IS NOT NULL
    GROUP BY FORMAT(order_date, 'yyyy-MM')
    ORDER BY sales_month;

#### Repeat customers

    SELECT
        customer_name,
        COUNT(DISTINCT order_id) AS order_count
    FROM Sales
    WHERE unit_price IS NOT NULL
    GROUP BY customer_name
    HAVING COUNT(DISTINCT order_id) > 1;

#### Average basket value

    SELECT
        AVG(order_total) AS average_basket
    FROM (
        SELECT
            order_id,
            SUM(quantity * unit_price) AS order_total
        FROM Sales
        WHERE unit_price IS NOT NULL
        GROUP BY order_id
    ) AS order_summary;

### 7. Results: Python versus SQL

| Metric | Python | SQL | Difference |
|---|---:|---:|---|
| Books revenue | 1,500 | 1,500 | None |
| Electronics revenue | 6,000 | 6,000 | None |
| Grocery revenue | 1,200 | 1,200 | None |
| Top customer | Ravi | Ravi | None |
| High-value orders | 4 | 4 | None |
| Low-value orders | 6 | 6 | None |
| January sales | 2,900 | 2,900 | None |
| February sales | 3,100 | 3,100 | None |
| March sales | 2,100 | 2,100 | None |
| April sales | 1,000 | 1,000 | None |
| Repeat customers | 2 | 2 | None |
| Average basket | 910 | 910 | None |

### 8. Why Plain Loops Can Be Better

Comprehensions are useful for concise transformations and filtering.

However, a plain loop is often better when:

- Several validation steps are required.
- Multiple conditions determine the outcome.
- Exceptions must be caught for individual records.
- Audit information must be recorded.
- Intermediate values need to be inspected.
- The operation has multiple side effects.

In this project, the record-validation pipeline uses a plain loop because each row needs validation, exception handling and rejection reporting.

### 9. Reconciliation Notes

Python and SQL produce matching results because both use:

- The same input records.
- The same valid-row filtering rule.
- The same revenue calculation.
- The same order-level aggregation.
- The same high-value threshold.

A difference can occur if the two systems handle missing prices differently.

For this assignment, the rejected record is excluded entirely from both calculations. If SQL instead treats a missing price as zero, its results may differ depending on the query and aggregation.

### 10. Conclusion

The assignment demonstrates functional data processing using comprehensions, generator expressions, `itertools`, `Counter` and `statistics.mean()`.

Custom exceptions allow invalid records to be reported without terminating the pipeline.

Comparing Python results with SQL Server results helps verify that both implementations follow the same business rules.
