"""
02 - Input Widgets
Run with: streamlit run apps/02_input_widgets.py
"""

import streamlit as st
import pandas as pd
from pathlib import Path

st.title("Input Widgets Demo")

DATA_PATH = Path(__file__).parent.parent / "data" / "sales_dashboard.csv"
df = pd.read_csv(DATA_PATH)
df["revenue"] = df["quantity"] * df["unit_price"]

# --- Text Input ---

st.header("1. Text Input")
search_term = st.text_input("Search for a product:", placeholder="e.g. Mouse")

if search_term:
    results = df[df["product_name"].str.contains(search_term, case=False)]
    st.write(f"Found **{len(results)}** orders matching '{search_term}'")
    st.dataframe(results)

st.markdown("---")

# --- Selectbox ---

st.header("2. Selectbox (single choice)")
categories = df["category"].unique().tolist()
selected_category = st.selectbox("Choose a category:", categories)
st.write(f"You selected: **{selected_category}**")

category_df = df[df["category"] == selected_category]
st.write(f"Orders in this category: {len(category_df)}")

st.markdown("---")

# --- Multiselect ---

st.header("3. Multiselect (multiple choices)")
regions = df["region"].unique().tolist()
selected_regions = st.multiselect("Choose regions:", regions, default=regions[:2])

if selected_regions:
    region_df = df[df["region"].isin(selected_regions)]
    st.write(f"Orders in selected regions: {len(region_df)}")
    st.dataframe(region_df.head(10))

st.markdown("---")

# --- Slider ---

st.header("4. Slider")
min_revenue, max_revenue = st.slider(
    "Filter by revenue range:",
    min_value=0.0,
    max_value=float(df["revenue"].max()),
    value=(0.0, float(df["revenue"].max())),
    format="$%.2f",
)
filtered = df[(df["revenue"] >= min_revenue) & (df["revenue"] <= max_revenue)]
st.write(f"Orders in range: {len(filtered)}")

st.markdown("---")

# --- Checkbox ---

st.header("5. Checkbox")
show_raw = st.checkbox("Show raw data")
if show_raw:
    st.dataframe(df)

# --- Button ---

st.header("6. Button")
if st.button("Show summary statistics"):
    st.write(df.describe())
