#!/usr/bin/env python3
"""Run the full analysis pipeline (Phases 3–6)."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from src.clean_data import run as clean_run
from src.eda import run as eda_run
from src.insights import run as insights_run
from src.sql_analysis import run as sql_run


def main() -> None:
    print("=" * 60)
    print("Sales Performance & Customer Insights — Analysis Pipeline")
    print("=" * 60)

    print("\n[Phase 3] Cleaning data...")
    df, stats = clean_run()
    print(f"  Rows: {stats['rows']:,} | Duplicates: {stats['duplicates']}")
    print(f"  Date range: {stats['date_range'][0]} -> {stats['date_range'][1]}")
    print(f"  Anomalies: {stats['big_loss_orders']} big-loss orders, {stats['heavy_discount_orders']} heavy discounts")

    print("\n[Phase 4] Running SQL analysis...")
    sql_results = sql_run(df)
    for name, frame in sql_results.items():
        print(f"  {name}: {len(frame)} rows")

    print("\n[Phase 5] Generating visualizations...")
    figures = eda_run(df)
    for fig in figures:
        print(f"  Saved outputs/figures/{fig}")

    print("\n[Phase 6] Writing business findings...")
    findings_path = insights_run(df)
    print(f"  Saved {findings_path}")

    print("\n" + "=" * 60)
    print("Done! Next steps:")
    print("  streamlit run dashboard/app.py")
    print("=" * 60)


if __name__ == "__main__":
    main()
