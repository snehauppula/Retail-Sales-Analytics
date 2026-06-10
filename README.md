# Sales Performance & Customer Insights Dashboard

End-to-end data analyst project analyzing a retail superstore's sales data — covering SQL depth, Python EDA, business storytelling, and an interactive dashboard.

## Problem Statement

> **"The sales team says revenue dropped 18% last quarter. Why? And what should we do?"**

This project investigates revenue, profit, regional performance, discount strategy, and customer churn risk using the [Superstore Dataset (Kaggle)](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final).

## Key Findings

- **Furniture / Tables destroy profit** — Tables alone lose ~$17K despite high sales; average discount of 26% on a low-margin category.
- **Central region underperforms** — 7.9% profit margin vs 14.9% in West (~47% gap); weak product mix and heavy discounting.
- **Discounts above 30% are profit-negative** — Q4 2017 revenue grew 18.6% YoY but profit fell 28%; margin compressed from 13.8% to 9.8%.

Full analysis: [`docs/findings.md`](docs/findings.md)

## Tools Used

| Tool | Purpose |
|------|---------|
| **Python / Pandas** | Data cleaning, feature engineering, EDA |
| **SQLite** | Interview-ready SQL (CTEs, window functions, aggregations) |
| **Matplotlib / Seaborn** | Static charts for reports |
| **Streamlit / Plotly** | Interactive dashboard |
| **Git** | Version control |

## Project Structure

```
├── data/
│   └── superstore.csv          # Raw dataset
├── src/
│   ├── clean_data.py           # Phase 3 — cleaning & features
│   ├── sql_analysis.py         # Phase 4 — SQLite pipeline
│   ├── eda.py                  # Phase 5 — visualizations
│   └── insights.py             # Phase 6 — findings generator
├── sql/                        # Standalone SQL queries (Q1–Q6)
├── docs/
│   ├── hypotheses.md           # Phase 1 — business framing
│   └── findings.md             # Phase 6 — generated report
├── dashboard/
│   └── app.py                  # Phase 7 — Streamlit dashboard
├── outputs/
│   ├── figures/                # Saved charts
│   └── sql_results/            # Query output CSVs
└── run_analysis.py             # One-command pipeline
```

## Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run full analysis pipeline
python run_analysis.py

# 3. Launch dashboard
streamlit run dashboard/app.py
```

### Dataset

The project includes `data/superstore.csv` (9,994 orders). To use the original Kaggle file:

1. Download from [Kaggle](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final)
2. Replace `data/superstore.csv`

## SQL Highlights

| Query | Technique | Business Question |
|-------|-----------|-------------------|
| `01_revenue_by_quarter.sql` | GROUP BY | How do revenue and margin trend over time? |
| `02_running_total.sql` | Window function | What's the cumulative revenue within each year? |
| `03_top_customers.sql` | CTE + NTILE | Who are the top 10% customers by spend? |
| `04_discount_loss_products.sql` | HAVING | Which discounted products lose money? |
| `05_regional_performance.sql` | Aggregation | Which regions underperform? |
| `06_churn_risk.sql` | CTE + date math | Which customers haven't ordered recently? |

## What I'd Do With More Time

- Build a **proper churn model** (RFM scoring + logistic regression) instead of a 6-month inactivity proxy
- Add **statistical tests** (chi-square, t-tests) to validate regional and discount hypotheses
- Deploy the dashboard to **Streamlit Cloud** with scheduled data refresh
- Connect to **PostgreSQL** and automate with dbt for production-grade analytics
- A/B test framework to measure impact of the recommended 20% discount cap

## License

Dataset: Kaggle / original source terms apply. Project code: MIT.
