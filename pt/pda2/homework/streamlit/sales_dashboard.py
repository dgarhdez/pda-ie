"""
Sales Dashboard — 5 Visualizations
Run with: streamlit run sales_dashboard.py
"""

import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# --- Page Config ---
st.set_page_config(page_title="Sales Dashboard", page_icon="📊", layout="wide")

# --- Load Data ---
DATA_PATH = Path(__file__).parent / "data" / "sales_dashboard.csv"


@st.cache_data
def load_data():
    df = pd.read_csv(DATA_PATH)
    df["order_date"] = pd.to_datetime(df["order_date"])
    df["revenue"] = df["quantity"] * df["unit_price"]
    df["month"] = df["order_date"].dt.to_period("M").astype(str)
    return df


df = load_data()

st.title("📊 Sales Dashboard")

# --- Sidebar Filters ---
st.sidebar.header("Filters")

min_date = df["order_date"].min().date()
max_date = df["order_date"].max().date()

start_date = st.sidebar.date_input("Start date", value=min_date, min_value=min_date, max_value=max_date)
end_date = st.sidebar.date_input("End date", value=max_date, min_value=min_date, max_value=max_date)

selected_categories = st.sidebar.multiselect(
    "Categories:",
    options=sorted(df["category"].unique()),
    default=sorted(df["category"].unique()),
)

selected_regions = st.sidebar.multiselect(
    "Regions:",
    options=sorted(df["region"].unique()),
    default=sorted(df["region"].unique()),
)

selected_statuses = st.sidebar.multiselect(
    "Status:",
    options=sorted(df["status"].unique()),
    default=sorted(df["status"].unique()),
)

# --- Apply Filters ---
filtered = df[
    (df["order_date"].dt.date >= start_date)
    & (df["order_date"].dt.date <= end_date)
    & (df["category"].isin(selected_categories))
    & (df["region"].isin(selected_regions))
    & (df["status"].isin(selected_statuses))
]

st.caption(f"Showing **{len(filtered)}** of {len(df)} orders")

# --- KPI Metrics ---
col1, col2, col3, col4 = st.columns(4)

total_revenue = filtered["revenue"].sum()
total_orders = len(filtered)
avg_order = filtered["revenue"].mean() if total_orders > 0 else 0
top_category = (
    filtered.groupby("category")["revenue"].sum().idxmax()
    if total_orders > 0
    else "N/A"
)

col1.metric("Total Revenue", f"${total_revenue:,.2f}")
col2.metric("Total Orders", f"{total_orders:,}")
col3.metric("Avg Order Value", f"${avg_order:,.2f}")
col4.metric("Top Category", top_category)

st.markdown("---")

# --- Visualizations ---
if total_orders == 0:
    st.info("No data to display. Adjust your filters.")
    st.stop()

# ----- Viz 1: Monthly Revenue Trend -----
st.subheader("1. Monthly Revenue Trend")

monthly = (
    filtered.groupby("month")["revenue"]
    .sum()
    .reset_index()
    .sort_values("month")
)

fig1 = px.line(
    monthly,
    x="month",
    y="revenue",
    markers=True,
    labels={"revenue": "Revenue ($)", "month": "Month"},
)
fig1.update_layout(hovermode="x unified")
st.plotly_chart(fig1, width="stretch")

# ----- Viz 2: Revenue by Category -----
st.subheader("2. Revenue by Category")

cat_revenue = (
    filtered.groupby("category")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=True)
)

fig2 = px.bar(
    cat_revenue,
    x="revenue",
    y="category",
    orientation="h",
    color="category",
    labels={"revenue": "Revenue ($)", "category": "Category"},
)
fig2.update_layout(showlegend=False)
st.plotly_chart(fig2, width="stretch")

# ----- Viz 3: Revenue by Region (Pie) -----
st.subheader("3. Revenue Distribution by Region")

region_revenue = filtered.groupby("region")["revenue"].sum().reset_index()

fig3 = px.pie(
    region_revenue,
    values="revenue",
    names="region",
    hole=0.4,
)
fig3.update_traces(textinfo="percent+label")
st.plotly_chart(fig3, width="stretch")

# ----- Viz 4: Sales Rep Performance -----
st.subheader("4. Sales Rep Performance")

rep_stats = (
    filtered.groupby("sales_rep")
    .agg(total_revenue=("revenue", "sum"), total_orders=("order_id", "count"))
    .reset_index()
    .sort_values("total_revenue", ascending=False)
)

fig4 = px.bar(
    rep_stats,
    x="sales_rep",
    y="total_revenue",
    color="total_orders",
    labels={
        "sales_rep": "Sales Rep",
        "total_revenue": "Revenue ($)",
        "total_orders": "Number of Orders",
    },
    color_continuous_scale="Blues",
)
st.plotly_chart(fig4, width="stretch")

# ----- Viz 5: Order Status by Category (Stacked Bar) -----
st.subheader("5. Order Status by Category")

status_cat = (
    filtered.groupby(["category", "status"])["order_id"]
    .count()
    .reset_index()
    .rename(columns={"order_id": "count"})
)

fig5 = px.bar(
    status_cat,
    x="category",
    y="count",
    color="status",
    barmode="stack",
    labels={"count": "Number of Orders", "category": "Category", "status": "Status"},
    color_discrete_map={
        "Completed": "#2ecc71",
        "Pending": "#f39c12",
        "Cancelled": "#e74c3c",
    },
)
st.plotly_chart(fig5, width="stretch")

# --- Data Table ---
st.markdown("---")
with st.expander("View Raw Data"):
    st.dataframe(filtered, width="stretch")
    csv_data = filtered.to_csv(index=False)
    st.download_button(
        label="Download as CSV",
        data=csv_data,
        file_name="filtered_sales_data.csv",
        mime="text/csv",
    )
