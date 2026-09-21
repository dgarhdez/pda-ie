"""
01 - Display Elements: Text and Data
Run with: streamlit run apps/01_text_and_data.py
"""

import streamlit as st
import pandas as pd
from pathlib import Path

# --- Text Elements ---

st.title("Display Elements Demo")
st.header("1. Text Elements")
st.subheader("Different ways to display text")

st.write("The `st.write()` function is the Swiss Army knife of Streamlit.")
st.write("It can render **markdown**, DataFrames, charts, and more.")

st.markdown("---")

# --- Data Display ---

st.header("2. Displaying Data")

DATA_PATH = Path(__file__).parent.parent / "data" / "sales_dashboard.csv"
df = pd.read_csv(DATA_PATH)

st.subheader("st.dataframe (interactive)")
st.write("Users can sort columns, resize, and search:")
st.dataframe(df.head(10))

st.subheader("st.table (static)")
st.write("A simple static table:")
st.table(df.head(5))

# --- Metrics ---

st.header("3. Metric Cards")

df["revenue"] = df["quantity"] * df["unit_price"]
total_revenue = df["revenue"].sum()
total_orders = len(df)
avg_order_value = df["revenue"].mean()

col1, col2, col3 = st.columns(3)
col1.metric("Total Revenue", f"${total_revenue:,.2f}", delta="+12.5%")
col2.metric("Total Orders", f"{total_orders:,}")
col3.metric("Avg Order Value", f"${avg_order_value:,.2f}", delta="-3.2%")

# --- JSON Display ---

st.header("4. JSON Display")

sample = df.head(2).to_dict(orient="records")
st.json(sample)
