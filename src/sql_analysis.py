"""Phase 4 — SQL analysis via SQLite."""

from __future__ import annotations

import sqlite3
from pathlib import Path

import pandas as pd

from src.config import DATABASE, SQL_DIR


def load_to_sqlite(df: pd.DataFrame, db_path: Path = DATABASE) -> sqlite3.Connection:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path)
    df.to_sql("orders", conn, if_exists="replace", index=False)
    return conn


def run_query(conn: sqlite3.Connection, sql: str) -> pd.DataFrame:
    return pd.read_sql_query(sql, conn)


def run_all_queries(conn: sqlite3.Connection) -> dict[str, pd.DataFrame]:
    queries = {
        "revenue_by_quarter": (SQL_DIR / "01_revenue_by_quarter.sql").read_text(),
        "running_total": (SQL_DIR / "02_running_total.sql").read_text(),
        "top_10pct_customers": (SQL_DIR / "03_top_customers.sql").read_text(),
        "discount_loss_products": (SQL_DIR / "04_discount_loss_products.sql").read_text(),
        "regional_performance": (SQL_DIR / "05_regional_performance.sql").read_text(),
        "churn_risk_customers": (SQL_DIR / "06_churn_risk.sql").read_text(),
    }
    return {name: run_query(conn, sql) for name, sql in queries.items()}


def save_query_results(results: dict[str, pd.DataFrame]) -> None:
    out = DATABASE.parent / "sql_results"
    out.mkdir(parents=True, exist_ok=True)
    for name, frame in results.items():
        frame.to_csv(out / f"{name}.csv", index=False)


def run(df: pd.DataFrame) -> dict[str, pd.DataFrame]:
    conn = load_to_sqlite(df)
    try:
        results = run_all_queries(conn)
        save_query_results(results)
        return results
    finally:
        conn.close()


if __name__ == "__main__":
    from src.clean_data import clean

    frames = run(clean())
    for key, frame in frames.items():
        print(f"\n=== {key} ({len(frame)} rows) ===")
        print(frame.head())
