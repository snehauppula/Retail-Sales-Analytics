-- Q4: Products with High Discount but Negative Profit
SELECT
  "Product Name",
  Category,
  ROUND(AVG(Discount) * 100, 1) AS avg_discount_pct,
  ROUND(SUM(Profit), 2) AS total_profit,
  COUNT(*) AS times_sold
FROM orders
WHERE Discount > 0.3
GROUP BY "Product Name", Category
HAVING SUM(Profit) < 0
ORDER BY total_profit ASC
LIMIT 15;
