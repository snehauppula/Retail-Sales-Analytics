# Phase 1 — Problem Framing

## Business Question

> **"The sales team says revenue dropped 18% last quarter. Why? And what should we do?"**

Before touching the data, we frame the problem as a manager would — with testable hypotheses, not premature conclusions.

---

## Context

A retail superstore operates across four U.S. regions, selling Furniture, Office Supplies, and Technology through Consumer, Corporate, and Home Office segments. Leadership is concerned about a recent performance dip and wants actionable recommendations, not just charts.

---

## Five Hypotheses

| # | Hypothesis | What we'd look for |
|---|-----------|-------------------|
| 1 | **Seasonal dip** — Q4 always softens after holiday rush | Quarter-over-quarter revenue decline across all categories |
| 2 | **Product category failing** — one category dragging totals down | Negative profit or declining sales in a single category (e.g. Furniture) |
| 3 | **Customer churn increasing** — repeat buyers leaving | Fewer orders per customer, growing inactive customer base |
| 4 | **Regional issue** — one geography underperforming | Margin or revenue gap between regions (e.g. Central vs West) |
| 5 | **Discount strategy hurting margins** — deep discounts boost volume but kill profit | High-discount orders with negative profit, margin compression despite revenue growth |

---

## Success Criteria

Analysis is complete when we can answer:

1. **Which products/regions are underperforming?**
2. **What's causing revenue or profit drops?**
3. **Which customers are at churn risk?**
4. **What should the business do next?**

---

## Analytical Approach

```
Hypotheses → Data Cleaning → SQL (aggregations, windows, CTEs)
          → Python EDA → Business Findings → Dashboard
```

Each phase validates or rejects a hypothesis with evidence, ending in specific, measurable recommendations.
