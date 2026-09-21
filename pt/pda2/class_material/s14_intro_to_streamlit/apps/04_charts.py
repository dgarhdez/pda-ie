"""
04 - Charts and Visualization
Run with: streamlit run apps/04_charts.py
"""

import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="Charts Demo", layout="wide")

DATA_PATH = Path(__file__).parent.parent / "data" / "sales_dashboard.csv"
df = pd.read_csv(DATA_PATH)
df["revenue"] = df["quantity"] * df["unit_price"]
df["order_date"] = pd.to_datetime(df["order_date"])

st.title("Charts and Visualization Demo")

# --- Sidebar controls ---

chart_type = st.sidebar.selectbox(
    "Choose a chart type:", ["Bar Chart", "Line Chart", "Pie Chart", "Scatter Plot"]
)

status_filter = st.sidebar.multiselect(
    "Order Status:", df["status"].unique().tolist(), default=["Completed"]
)

filtered = df[df["status"].isin(status_filter)]

# --- Plotly Charts ---

st.header(f"Plotly: {chart_type}")

if chart_type == "Bar Chart":
    revenue_by_category = (
        filtered.groupby("category")["revenue"].sum().reset_index()
    )
    fig = px.bar(
        revenue_by_category,
        x="category",
        y="revenue",
        title="Revenue by Category",
        labels={"revenue": "Revenue ($)", "category": "Category"},
        color="category",
    )
    st.plotly_chart(fig, use_container_width=True)

elif chart_type == "Line Chart":
    monthly = (
        filtered.groupby(filtered["order_date"].dt.to_period("M"))["revenue"]
        .sum()
        .reset_index()
    )
    monthly["order_date"] = monthly["order_date"].astype(str)
    fig = px.line(
        monthly,
        x="order_date",
        y="revenue",
        title="Monthly Revenue Trend",
        labels={"revenue": "Revenue ($)", "order_date": "Month"},
        markers=True,
    )
    st.plotly_chart(fig, use_container_width=True)

elif chart_type == "Pie Chart":
    revenue_by_region = (
        filtered.groupby("region")["revenue"].sum().reset_index()
    )
    fig = px.pie(
        revenue_by_region,
        values="revenue",
        names="region",
        title="Revenue by Region",
    )
    st.plotly_chart(fig, use_container_width=True)

elif chart_type == "Scatter Plot":
    fig = px.scatter(
        filtered,
        x="quantity",
        y="unit_price",
        color="category",
        size="revenue",
        title="Quantity vs Unit Price",
        labels={"quantity": "Quantity", "unit_price": "Unit Price ($)"},
        hover_data=["product_name", "region"],
    )
    st.plotly_chart(fig, use_container_width=True)

# --- Additional Plotly Charts ---

st.markdown("---")
st.header("More Plotly Examples")

st.subheader("Order Count by Category")
category_counts = filtered["category"].value_counts().reset_index()
category_counts.columns = ["category", "count"]
fig = px.bar(
    category_counts,
    x="category",
    y="count",
    title="Number of Orders by Category",
    labels={"count": "Number of Orders", "category": "Category"},
    color="category",
)
st.plotly_chart(fig, use_container_width=True)

st.subheader("Daily Revenue Trend")
daily_revenue = filtered.groupby("order_date")["revenue"].sum().reset_index()
fig = px.line(
    daily_revenue,
    x="order_date",
    y="revenue",
    title="Daily Revenue",
    labels={"revenue": "Revenue ($)", "order_date": "Date"},
)
st.plotly_chart(fig, use_container_width=True)
