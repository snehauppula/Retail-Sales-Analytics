-- Q1: Revenue by Quarter (Trend Analysis)
SELECT
  Year,
  Quarter,
  ROUND(SUM(Sales), 2) AS total_revenue,
  ROUND(SUM(Profit), 2) AS total_profit,
  ROUND(SUM(Profit) / SUM(Sales) * 100, 2) AS profit_margin_pct
FROM orders
GROUP BY Year, Quarter
ORDER BY Year, Quarter;
