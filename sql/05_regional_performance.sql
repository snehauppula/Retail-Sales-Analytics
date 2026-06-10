-- Q5: Regional performance summary
SELECT
  Region,
  ROUND(SUM(Sales), 2) AS total_revenue,
  ROUND(SUM(Profit), 2) AS total_profit,
  ROUND(SUM(Profit) / SUM(Sales) * 100, 2) AS profit_margin_pct,
  ROUND(AVG(Discount) * 100, 1) AS avg_discount_pct,
  COUNT(DISTINCT "Customer Name") AS unique_customers
FROM orders
GROUP BY Region
ORDER BY profit_margin_pct DESC;
