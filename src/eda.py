"""Phase 5 — Exploratory data analysis and visualizations."""

from __future__ import annotations

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from src.config import FIGURES_DIR

sns.set_theme(style="whitegrid", palette="muted")


def _save(fig: plt.Figure, name: str) -> None:
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    path = FIGURES_DIR / name
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)


def plot_monthly_revenue(df: pd.DataFrame) -> None:
    monthly = df.groupby(["Year", "Month"], as_index=False)["Sales"].sum()
    monthly["period"] = pd.to_datetime(
        monthly["Year"].astype(str) + "-" + monthly["Month"].astype(str) + "-01"
    )
    fig, ax = plt.subplots(figsize=(12, 5))
    ax.plot(monthly["period"], monthly["Sales"], marker="o", linewidth=2, color="#2563eb")
    ax.set_title("Monthly Revenue Trend")
    ax.set_ylabel("Revenue ($)")
    ax.set_xlabel("")
    fig.autofmt_xdate()
    _save(fig, "01_monthly_revenue.png")


def plot_profit_by_category(df: pd.DataFrame) -> None:
    profit = df.groupby("Category")["Profit"].sum().sort_values()
    fig, ax = plt.subplots(figsize=(8, 5))
    profit.plot(kind="barh", ax=ax, color="steelblue")
    ax.set_title("Profit by Product Category")
    ax.set_xlabel("Total Profit ($)")
    ax.axvline(0, color="red", linestyle="--", alpha=0.6)
    _save(fig, "02_profit_by_category.png")


def plot_discount_vs_profit(df: pd.DataFrame) -> None:
    fig, ax = plt.subplots(figsize=(9, 6))
    sns.scatterplot(data=df, x="Discount", y="Profit", hue="Category", alpha=0.4, ax=ax)
    ax.axhline(0, color="red", linestyle="--")
    ax.set_title("Does Discounting Kill Profit?")
    _save(fig, "03_discount_vs_profit.png")


def plot_regional_heatmap(df: pd.DataFrame) -> None:
    pivot = df.pivot_table(values="Profit", index="Region", columns="Category", aggfunc="sum")
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.heatmap(pivot, annot=True, fmt=".0f", cmap="RdYlGn", center=0, ax=ax)
    ax.set_title("Profit by Region × Category")
    _save(fig, "04_regional_heatmap.png")


def plot_quarterly_margin(df: pd.DataFrame) -> None:
    q = (
        df.groupby(["Year", "Quarter"], as_index=False)
        .agg(revenue=("Sales", "sum"), profit=("Profit", "sum"))
    )
    q["margin_pct"] = q["profit"] / q["revenue"] * 100
    q["label"] = q["Year"].astype(str) + " Q" + q["Quarter"].astype(str)

    fig, ax1 = plt.subplots(figsize=(12, 5))
    ax2 = ax1.twinx()
    ax1.bar(q["label"], q["revenue"], alpha=0.5, color="#93c5fd", label="Revenue")
    ax2.plot(q["label"], q["margin_pct"], color="#dc2626", marker="o", linewidth=2, label="Margin %")
    ax1.set_title("Quarterly Revenue vs Profit Margin")
    ax1.set_ylabel("Revenue ($)")
    ax2.set_ylabel("Margin (%)")
    ax1.tick_params(axis="x", rotation=45)
    _save(fig, "05_quarterly_revenue_margin.png")


def run(df: pd.DataFrame) -> list[str]:
    plot_monthly_revenue(df)
    plot_profit_by_category(df)
    plot_discount_vs_profit(df)
    plot_regional_heatmap(df)
    plot_quarterly_margin(df)
    return sorted(p.name for p in FIGURES_DIR.glob("*.png"))


if __name__ == "__main__":
    from src.clean_data import clean

    paths = run(clean())
    print("Saved:", *paths, sep="\n  ")
