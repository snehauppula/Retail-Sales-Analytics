"""Phase 7 — Interactive Sales Performance Dashboard (Streamlit)."""

from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.clean_data import clean, load_raw

st.set_page_config(
    page_title="Sales Performance Dashboard",
    page_icon="📊",
    layout="wide",
)


@st.cache_data
def load_data() -> pd.DataFrame:
    clean_path = ROOT / "data" / "superstore_clean.csv"
    if clean_path.exists():
        df = pd.read_csv(clean_path, parse_dates=["Order Date", "Ship Date"])
    else:
        df = clean(load_raw())
    return df


def kpi_card(label: str, value: str, delta: str | None = None) -> None:
    st.metric(label, value, delta)


def main() -> None:
    df = load_data()

    st.title("Sales Performance & Customer Insights")
    st.caption("Superstore retail analysis — revenue, profit, regions, and churn risk")

    # Sidebar filters
    st.sidebar.header("Filters")
    years = sorted(df["Year"].unique())
    selected_years = st.sidebar.multiselect("Year", years, default=years)
    regions = sorted(df["Region"].unique())
    selected_regions = st.sidebar.multiselect("Region", regions, default=regions)
    categories = sorted(df["Category"].unique())
    selected_categories = st.sidebar.multiselect("Category", categories, default=categories)

    filtered = df[
        df["Year"].isin(selected_years)
        & df["Region"].isin(selected_regions)
        & df["Category"].isin(selected_categories)
    ]

    if filtered.empty:
        st.warning("No data matches the selected filters.")
        return

    total_revenue = filtered["Sales"].sum()
    total_profit = filtered["Profit"].sum()
    margin = total_profit / total_revenue * 100 if total_revenue else 0
    top_region = (
        filtered.groupby("Region")["Profit"].sum().idxmax()
        if not filtered.empty
        else "—"
    )
    avg_discount = filtered["Discount"].mean() * 100
    order_count = filtered["Order ID"].nunique()

    c1, c2, c3, c4, c5, c6 = st.columns(6)
    with c1:
        kpi_card("Total Revenue", f"${total_revenue:,.0f}")
    with c2:
        kpi_card("Total Profit", f"${total_profit:,.0f}")
    with c3:
        kpi_card("Profit Margin", f"{margin:.1f}%")
    with c4:
        kpi_card("Top Region", top_region)
    with c5:
        kpi_card("Avg Discount", f"{avg_discount:.1f}%")
    with c6:
        kpi_card("Orders", f"{order_count:,}")

    tab_trends, tab_products, tab_regions, tab_customers, tab_data = st.tabs(
        ["Trends", "Products", "Regions", "Customers", "Raw Data"]
    )

    with tab_trends:
        col_a, col_b = st.columns(2)

        monthly = (
            filtered.groupby(["Year", "Month"], as_index=False)
            .agg(revenue=("Sales", "sum"), profit=("Profit", "sum"))
        )
        monthly["period"] = pd.to_datetime(
            monthly["Year"].astype(str) + "-" + monthly["Month"].astype(str) + "-01"
        )

        with col_a:
            fig_rev = px.area(
                monthly,
                x="period",
                y="revenue",
                title="Monthly Revenue Trend",
                labels={"revenue": "Revenue ($)", "period": ""},
            )
            fig_rev.update_layout(margin=dict(l=20, r=20, t=40, b=20))
            st.plotly_chart(fig_rev, use_container_width=True)

        with col_b:
            quarterly = (
                filtered.groupby(["Year", "Quarter"], as_index=False)
                .agg(revenue=("Sales", "sum"), profit=("Profit", "sum"))
            )
            quarterly["margin"] = quarterly["profit"] / quarterly["revenue"] * 100
            quarterly["label"] = (
                quarterly["Year"].astype(str) + " Q" + quarterly["Quarter"].astype(str)
            )
            fig_q = go.Figure()
            fig_q.add_trace(
                go.Bar(x=quarterly["label"], y=quarterly["revenue"], name="Revenue", opacity=0.6)
            )
            fig_q.add_trace(
                go.Scatter(
                    x=quarterly["label"],
                    y=quarterly["margin"],
                    name="Margin %",
                    yaxis="y2",
                    line=dict(color="#dc2626", width=2),
                )
            )
            fig_q.update_layout(
                title="Quarterly Revenue vs Margin",
                yaxis=dict(title="Revenue ($)"),
                yaxis2=dict(title="Margin (%)", overlaying="y", side="right"),
                margin=dict(l=20, r=20, t=40, b=20),
            )
            st.plotly_chart(fig_q, use_container_width=True)

    with tab_products:
        col_a, col_b = st.columns(2)

        cat_profit = filtered.groupby("Category", as_index=False)["Profit"].sum()
        with col_a:
            fig_cat = px.bar(
                cat_profit,
                x="Category",
                y="Profit",
                title="Profit by Category",
                color="Profit",
                color_continuous_scale="RdYlGn",
            )
            st.plotly_chart(fig_cat, use_container_width=True)

        with col_b:
            fig_disc = px.scatter(
                filtered,
                x="Discount",
                y="Profit",
                color="Category",
                opacity=0.4,
                title="Discount vs Profit",
                labels={"Discount": "Discount Rate"},
            )
            fig_disc.add_hline(y=0, line_dash="dash", line_color="red")
            st.plotly_chart(fig_disc, use_container_width=True)

        sub_loss = (
            filtered.groupby(["Category", "Sub-Category"], as_index=False)
            .agg(profit=("Profit", "sum"), sales=("Sales", "sum"))
            .sort_values("profit")
            .head(10)
        )
        st.subheader("Lowest-Profit Sub-Categories")
        st.dataframe(sub_loss, use_container_width=True, hide_index=True)

    with tab_regions:
        col_a, col_b = st.columns(2)

        regional = (
            filtered.groupby("Region", as_index=False)
            .agg(revenue=("Sales", "sum"), profit=("Profit", "sum"))
        )
        regional["margin"] = regional["profit"] / regional["revenue"] * 100

        with col_a:
            fig_reg = px.bar(
                regional,
                x="Region",
                y="margin",
                title="Profit Margin by Region",
                color="margin",
                color_continuous_scale="Blues",
            )
            st.plotly_chart(fig_reg, use_container_width=True)

        with col_b:
            pivot = filtered.pivot_table(
                values="Profit", index="Region", columns="Category", aggfunc="sum", fill_value=0
            )
            fig_heat = px.imshow(
                pivot,
                text_auto=".0f",
                color_continuous_scale="RdYlGn",
                title="Profit Heatmap — Region × Category",
            )
            st.plotly_chart(fig_heat, use_container_width=True)

    with tab_customers:
        cust = (
            filtered.groupby("Customer Name", as_index=False)
            .agg(revenue=("Sales", "sum"), orders=("Order ID", "nunique"), profit=("Profit", "sum"))
            .sort_values("revenue", ascending=False)
        )

        col_a, col_b = st.columns(2)
        with col_a:
            st.subheader("Top 15 Customers by Revenue")
            st.dataframe(cust.head(15), use_container_width=True, hide_index=True)

        with col_b:
            segment = filtered.groupby("Segment", as_index=False)["Sales"].sum()
            fig_seg = px.pie(segment, names="Segment", values="Sales", title="Revenue by Segment")
            st.plotly_chart(fig_seg, use_container_width=True)

        max_date = filtered["Order Date"].max()
        cutoff = max_date - pd.Timedelta(days=180)
        last_order = filtered.groupby("Customer Name")["Order Date"].max()
        at_risk_names = last_order[last_order < cutoff].index
        at_risk = cust[cust["Customer Name"].isin(at_risk_names)].sort_values("revenue", ascending=False)

        st.subheader(f"Churn Risk — No Order in 6+ Months ({len(at_risk)} customers)")
        st.dataframe(at_risk.head(20), use_container_width=True, hide_index=True)

    with tab_data:
        st.dataframe(filtered, use_container_width=True, hide_index=True)
        st.download_button(
            "Download filtered CSV",
            filtered.to_csv(index=False).encode("utf-8"),
            "superstore_filtered.csv",
            "text/csv",
        )


if __name__ == "__main__":
    main()
