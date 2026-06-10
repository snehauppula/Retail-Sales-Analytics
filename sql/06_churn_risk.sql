-- Q6: Churn risk — customers inactive 180+ days from latest order date
WITH latest AS (
  SELECT MAX("Order Date") AS max_date FROM orders
),
customer_activity AS (
  SELECT
    "Customer Name",
    MAX("Order Date") AS last_order_date,
    SUM(Sales) AS lifetime_revenue,
    COUNT(DISTINCT "Order ID") AS order_count
  FROM orders
  GROUP BY "Customer Name"
)
SELECT
  ca."Customer Name",
  ca.last_order_date,
  ca.lifetime_revenue,
  ca.order_count,
  CAST(julianday(latest.max_date) - julianday(ca.last_order_date) AS INTEGER) AS days_since_last_order
FROM customer_activity ca
CROSS JOIN latest
WHERE julianday(latest.max_date) - julianday(ca.last_order_date) >= 180
ORDER BY ca.lifetime_revenue DESC;
