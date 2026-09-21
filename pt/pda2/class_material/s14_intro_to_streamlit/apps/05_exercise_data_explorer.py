"""
05 - Exercise: Build a Data Explorer
Run with: streamlit run apps/05_exercise_data_explorer.py

Requirements:
- Sidebar with category filter (multiselect) and region filter (multiselect)
- 3 KPI metric cards in a row: Total Revenue, Number of Orders, Avg Order Value
- Filtered data table
- Bar chart showing revenue by category
"""

import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="Data Explorer", layout="wide")

# --- Load Data ---
DATA_PATH = Path(__file__).parent.parent / "data" / "sales_dashboard.csv"
df = pd.read_csv(DATA_PATH)
df["revenue"] = df["quantity"] * df["unit_price"]

st.title("Sales Data Explorer")

# --- TODO 1: Create sidebar filters ---
# Add a multiselect for categories (default: all categories)
# Add a multiselect for regions (default: all regions)


# --- TODO 2: Apply filters to the DataFrame ---
# Create a `filtered` variable with the filtered DataFrame


# --- TODO 3: Display KPI metrics in 3 columns ---
# Column 1: Total Revenue (formatted as $X,XXX.XX)
# Column 2: Number of Orders
# Column 3: Average Order Value (formatted as $X,XXX.XX)


# --- TODO 4: Show filtered data table ---
# Display the filtered DataFrame using st.dataframe


# --- TODO 5: Create a bar chart ---
# Group filtered data by category, sum the revenue
# Create a Plotly bar chart and display it with st.plotly_chart
