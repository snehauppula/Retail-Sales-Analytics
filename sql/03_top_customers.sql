-- Q3: CTE — Top 10% Customers by Revenue
WITH customer_revenue AS (
  SELECT
    "Customer Name",
    SUM(Sales) AS total_spent,
    COUNT(DISTINCT "Order ID") AS order_count
  FROM orders
  GROUP BY "Customer Name"
),
ranked AS (
  SELECT
    *,
    NTILE(10) OVER (ORDER BY total_spent DESC) AS decile
  FROM customer_revenue
)
SELECT *
FROM ranked
WHERE decile = 1
ORDER BY total_spent DESC;
