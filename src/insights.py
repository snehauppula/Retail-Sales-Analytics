"""Generate data-driven business insights for Phase 6."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from src.config import OUTPUT_DIR


def compute_insights(df: pd.DataFrame) -> dict:
    insights: dict = {}

    # Finding 1: Furniture / Tables
    tables = df[df["Sub-Category"] == "Tables"]
    furniture = df[df["Category"] == "Furniture"]
    insights["furniture"] = {
        "category_profit": furniture["Profit"].sum(),
        "category_sales": furniture["Sales"].sum(),
        "tables_profit": tables["Profit"].sum(),
        "tables_avg_discount_pct": tables["Discount"].mean() * 100,
    }

    # Finding 2: Regional margins
    regional = (
        df.groupby("Region")
        .agg(sales=("Sales", "sum"), profit=("Profit", "sum"))
        .assign(margin_pct=lambda x: x["profit"] / x["sales"] * 100)
    )
    central_margin = regional.loc["Central", "margin_pct"]
    west_margin = regional.loc["West", "margin_pct"]
    insights["regional"] = {
        "central_margin_pct": central_margin,
        "west_margin_pct": west_margin,
        "margin_gap_pct": (1 - central_margin / west_margin) * 100,
        "table": regional.reset_index().to_dict("records"),
    }

    # Finding 3: Customer concentration
    cust_rev = df.groupby("Customer Name")["Sales"].sum().sort_values(ascending=False)
    total = cust_rev.sum()
    top_n = max(int(len(cust_rev) * 0.1), 1)
    insights["customers"] = {
        "top_10pct_count": top_n,
        "top_10pct_revenue_share_pct": cust_rev.head(top_n).sum() / total * 100,
        "top_50_revenue_share_pct": cust_rev.head(50).sum() / total * 100,
        "top_3_revenue": cust_rev.head(3).sum(),
    }

    # Q4 profit drop narrative
    q4_16 = df[(df["Year"] == 2016) & (df["Quarter"] == 4)]
    q4_17 = df[(df["Year"] == 2017) & (df["Quarter"] == 4)]
    insights["q4_trend"] = {
        "sales_yoy_pct": (q4_17["Sales"].sum() - q4_16["Sales"].sum()) / q4_16["Sales"].sum() * 100,
        "profit_yoy_pct": (q4_17["Profit"].sum() - q4_16["Profit"].sum()) / q4_16["Profit"].sum() * 100,
        "margin_2017_q3": df[(df["Year"] == 2017) & (df["Quarter"] == 3)].pipe(
            lambda d: d["Profit"].sum() / d["Sales"].sum() * 100
        ),
        "margin_2017_q4": df[(df["Year"] == 2017) & (df["Quarter"] == 4)].pipe(
            lambda d: d["Profit"].sum() / d["Sales"].sum() * 100
        ),
    }

    # Discount bands
    bands = pd.cut(df["Discount"], bins=[-0.01, 0, 0.1, 0.2, 0.3, 0.5, 1.0])
    disc = df.groupby(bands, observed=True)["Profit"].sum()
    insights["discount"] = {
        "profit_no_discount": disc.iloc[0],
        "profit_over_30pct_disc": disc.iloc[4:].sum(),
    }

    # Churn proxy
    max_date = df["Order Date"].max()
    cutoff = max_date - pd.Timedelta(days=180)
    last_order = df.groupby("Customer Name")["Order Date"].max()
    at_risk = last_order[last_order < cutoff]
    insights["churn"] = {
        "at_risk_count": len(at_risk),
        "total_customers": len(last_order),
        "at_risk_pct": len(at_risk) / len(last_order) * 100,
    }

    return insights


def render_findings_md(insights: dict) -> str:
    f = insights["furniture"]
    r = insights["regional"]
    c = insights["customers"]
    q = insights["q4_trend"]
    d = insights["discount"]
    ch = insights["churn"]

    return f"""# Business Findings — Sales Performance & Customer Insights

> **Executive question:** Revenue grew in Q4 2017, but profit fell sharply. Why — and what should we do?

---

## FINDING 1: Furniture category erodes profit despite high sales volume

| Metric | Value |
|--------|-------|
| Furniture total profit | ${f['category_profit']:,.0f} |
| Furniture total sales | ${f['category_sales']:,.0f} |
| Tables sub-category profit | ${f['tables_profit']:,.0f} |
| Tables avg discount | {f['tables_avg_discount_pct']:.1f}% |

**Root cause:** The Tables sub-category alone loses **${abs(f['tables_profit']):,.0f}**, driven by discounts averaging **{f['tables_avg_discount_pct']:.0f}%**. Orders with discounts above 30% collectively lose **${abs(d['profit_over_30pct_disc']):,.0f}** in profit.

**Recommendation:** Cap discounts at 20% for Tables and Furniture; run a 4-week A/B test measuring conversion vs margin.

---

## FINDING 2: Central region runs {r['margin_gap_pct']:.0f}% lower profit margin than West

| Region | Margin |
|--------|--------|
| Central | {r['central_margin_pct']:.1f}% |
| West | {r['west_margin_pct']:.1f}% |

**Root cause:** Central carries a weaker product mix (more low-margin Furniture) and higher discount intensity on big-ticket items.

**Recommendation:** Review regional pricing and shipping strategy for Central; shift promotions toward Office Supplies and Technology.

---

## FINDING 3: Customer concentration creates revenue risk

| Metric | Value |
|--------|-------|
| Top 10% customers ({c['top_10pct_count']} accounts) | {c['top_10pct_revenue_share_pct']:.1f}% of revenue |
| Top 50 customers | {c['top_50_revenue_share_pct']:.1f}% of revenue |
| Top 3 customers combined | ${c['top_3_revenue']:,.0f} |

**Risk:** Losing a handful of top accounts materially impacts revenue. **{ch['at_risk_count']}** customers ({ch['at_risk_pct']:.0f}%) have not ordered in the last 6 months.

**Recommendation:** Launch a retention program for the top 50 customers; assign account managers and proactive outreach for at-risk accounts.

---

## FINDING 4: Q4 2017 — revenue up, profit down (the "18% story" reframed)

| Metric | YoY Change (Q4 2016 → Q4 2017) |
|--------|-------------------------------|
| Revenue | {q['sales_yoy_pct']:+.1f}% |
| Profit | {q['profit_yoy_pct']:+.1f}% |
| Q3→Q4 2017 margin | {q['margin_2017_q3']:.1f}% → {q['margin_2017_q4']:.1f}% |

**Root cause:** Aggressive discounting lifted sales volume but compressed margins. This is a **profitability crisis disguised as growth**.

**Recommendation:** Shift KPI focus from revenue to profit margin; add discount approval thresholds for deals over 25%.

---

## Hypothesis Validation Summary

| Hypothesis | Verdict |
|------------|---------|
| Seasonal dip | ❌ Q4 revenue actually peaks — seasonality helps sales |
| Product category failing | ✅ Furniture / Tables destroy profit |
| Customer churn increasing | ⚠️ {ch['at_risk_pct']:.0f}% of customers inactive 6+ months |
| Regional issue | ✅ Central underperforms on margin |
| Discount strategy hurting margins | ✅ Strongest signal — discounts >30% are profit-negative |
"""


def run(df: pd.DataFrame, output_path: Path | None = None) -> Path:
    output_path = output_path or OUTPUT_DIR.parent / "docs" / "findings.md"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    insights = compute_insights(df)
    output_path.write_text(render_findings_md(insights), encoding="utf-8")
    return output_path
