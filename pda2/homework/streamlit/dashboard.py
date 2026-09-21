"""
Streamlit Homework: Sales Dashboard
Run with: streamlit run dashboard.py

Build a complete sales dashboard with:
- Sidebar filters (date range, category, region, status)
- KPI metrics row
- Multiple chart tabs (Overview, By Category, By Region, Data)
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
    return df


df = load_data()

st.title("📊 Sales Dashboard")

# =====================================================================
# TODO 1: Sidebar Filters
# =====================================================================
# Create a sidebar with the following filters:
#
# 1. Date range:
#    - Use st.sidebar.date_input for a start date and an end date
#    - Default to the min and max dates in the dataset
#
# 2. Categories:
#    - Use st.sidebar.multiselect
#    - Options: all unique categories from the dataset
#    - Default: all selected
#
# 3. Regions:
#    - Use st.sidebar.multiselect
#    - Options: all unique regions from the dataset
#    - Default: all selected
#
# 4. Status:
#    - Use st.sidebar.multiselect
#    - Options: all unique statuses from the dataset
#    - Default: all selected

st.sidebar.header("Filters")

# Your filter code here...


# =====================================================================
# TODO 2: Apply Filters
# =====================================================================
# Filter the DataFrame using all the sidebar values from TODO 1.
# Combine conditions with & (and).
# Store the result in a variable called `filtered`.
#
# Hint: df["order_date"].dt.date converts datetime to date for comparison

filtered = df  # Replace this with the filtered version


# =====================================================================
# TODO 3: KPI Metrics Row
# =====================================================================
# Create 4 columns using st.columns(4) and display these metrics:
#
# Column 1: Total Revenue — sum of filtered["revenue"], formatted as $X,XXX.XX
# Column 2: Total Orders — number of rows in filtered
# Column 3: Average Order Value — mean of filtered["revenue"], formatted as $X,XXX.XX
# Column 4: Top Category — category with the highest total revenue
#
# Hint: Use col.metric("Label", "Value")
# Hint: Handle the case where filtered is empty (total_orders == 0)


# =====================================================================
# TODO 4: Visualization Tabs
# =====================================================================
# Create 4 tabs: "Overview", "By Category", "By Region", "Data"
#
# Overview tab:
#   - Monthly revenue line chart
#   - Group by month: filtered.groupby(filtered["order_date"].dt.to_period("M"))
#   - Use px.line with markers=True
#
# By Category tab:
#   - Horizontal bar chart of revenue by category
#   - Use px.bar with orientation="h"
#   - Sort by revenue ascending (so highest is at top)
#
# By Region tab:
#   - Pie chart of revenue by region
#   - Use px.pie
#
# Data tab:
#   - Display the filtered DataFrame with st.dataframe
#   - Add a download button using st.download_button to export as CSV
#
# For all charts, use st.plotly_chart(fig, use_container_width=True)
# Add st.info("No data to display.") when filtered is empty
