-- Q2: Window Function — Running Total by Year
SELECT
  "Order Date",
  Sales,
  Year,
  ROUND(
    SUM(Sales) OVER (
      PARTITION BY Year
      ORDER BY "Order Date"
    ),
    2
  ) AS running_revenue
FROM orders
ORDER BY Year, "Order Date";
