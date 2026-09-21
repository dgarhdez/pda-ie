"""
03 - Layout and Organization
Run with: streamlit run apps/03_layout.py
"""

import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(page_title="Layout Demo", layout="wide")

DATA_PATH = Path(__file__).parent.parent / "data" / "sales_dashboard.csv"
df = pd.read_csv(DATA_PATH)
df["revenue"] = df["quantity"] * df["unit_price"]

# --- Sidebar ---

st.sidebar.title("Filters")
st.sidebar.write("Use these controls to filter the data.")

selected_categories = st.sidebar.multiselect(
    "Categories:", df["category"].unique().tolist(), default=df["category"].unique().tolist()
)
selected_regions = st.sidebar.multiselect(
    "Regions:", df["region"].unique().tolist(), default=df["region"].unique().tolist()
)
selected_statuses = st.sidebar.multiselect(
    "Status:", df["status"].unique().tolist(), default=["Completed"]
)

# Apply filters
filtered = df[
    (df["category"].isin(selected_categories))
    & (df["region"].isin(selected_regions))
    & (df["status"].isin(selected_statuses))
]

# --- Main content ---

st.title("Layout and Organization Demo")
st.write(f"Showing **{len(filtered)}** of {len(df)} orders")

# --- Columns ---

st.header("Columns Layout")

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Revenue", f"${filtered['revenue'].sum():,.2f}")
col2.metric("Orders", f"{len(filtered):,}")
col3.metric("Avg Quantity", f"{filtered['quantity'].mean():.1f}")
col4.metric("Categories", f"{filtered['category'].nunique()}")

# --- Tabs ---

st.header("Tabs Layout")

tab1, tab2, tab3 = st.tabs(["By Category", "By Region", "Raw Data"])

with tab1:
    category_summary = (
        filtered.groupby("category")["revenue"]
        .agg(["sum", "count"])
        .rename(columns={"sum": "Total Revenue", "count": "Orders"})
        .sort_values("Total Revenue", ascending=False)
    )
    st.dataframe(category_summary, use_container_width=True)

with tab2:
    region_summary = (
        filtered.groupby("region")["revenue"]
        .agg(["sum", "count"])
        .rename(columns={"sum": "Total Revenue", "count": "Orders"})
        .sort_values("Total Revenue", ascending=False)
    )
    st.dataframe(region_summary, use_container_width=True)

with tab3:
    st.dataframe(filtered, use_container_width=True)

# --- Expander ---

st.header("Expander (Collapsible Sections)")

with st.expander("Click to see summary statistics"):
    st.write(filtered.describe())

with st.expander("Click to see column info"):
    st.write(f"**Columns:** {', '.join(filtered.columns.tolist())}")
    st.write(f"**Shape:** {filtered.shape[0]} rows x {filtered.shape[1]} columns")
    st.write(f"**Date range:** {filtered['order_date'].min()} to {filtered['order_date'].max()}")
