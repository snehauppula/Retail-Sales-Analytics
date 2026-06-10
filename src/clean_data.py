"""Phase 3 — Data cleaning and feature engineering."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from src.config import CLEAN_CSV, RAW_CSV


def load_raw() -> pd.DataFrame:
    return pd.read_csv(RAW_CSV, encoding="latin1")


def clean(df: pd.DataFrame | None = None) -> pd.DataFrame:
    if df is None:
        df = load_raw()

    df = df.copy()
    df["Order Date"] = pd.to_datetime(df["Order Date"])
    df["Ship Date"] = pd.to_datetime(df["Ship Date"])

    df["Delivery Days"] = (df["Ship Date"] - df["Order Date"]).dt.days
    df["Year"] = df["Order Date"].dt.year
    df["Month"] = df["Order Date"].dt.month
    df["Quarter"] = df["Order Date"].dt.quarter
    df["YearMonth"] = df["Order Date"].dt.to_period("M").astype(str)

    return df


def profile(df: pd.DataFrame) -> dict:
    return {
        "rows": len(df),
        "columns": len(df.columns),
        "missing": df.isnull().sum().to_dict(),
        "duplicates": int(df.duplicated().sum()),
        "date_range": (str(df["Order Date"].min()), str(df["Order Date"].max())),
        "big_loss_orders": int((df["Profit"] < -500).sum()),
        "heavy_discount_orders": int((df["Discount"] > 0.5).sum()),
    }


def save_clean(df: pd.DataFrame) -> Path:
    CLEAN_CSV.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(CLEAN_CSV, index=False)
    return CLEAN_CSV


def run() -> tuple[pd.DataFrame, dict]:
    df = clean()
    stats = profile(df)
    save_clean(df)
    return df, stats


if __name__ == "__main__":
    from src.config import CLEAN_CSV

    frame, summary = run()
    print(f"Cleaned {summary['rows']:,} rows → {CLEAN_CSV}")
    print(f"Duplicates: {summary['duplicates']}, big losses: {summary['big_loss_orders']}")
