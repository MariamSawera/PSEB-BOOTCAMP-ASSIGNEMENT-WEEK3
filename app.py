import pandas as pd
import streamlit as st

st.set_page_config(page_title="Order Insights Dashboard", layout="wide")

# Load the cleaned data
df = pd.read_csv("data/orders_clean.csv")

# Dashboard title
st.title("Order Insights Dashboard")

# Region filter (in the sidebar)
regions = sorted(df["region"].unique())
selected_regions = st.sidebar.multiselect("Select region(s)", regions, default=regions)
filtered = df[df["region"].isin(selected_regions)]

# KPIs
col1, col2 = st.columns(2)
col1.metric("Total Orders", len(filtered))
col2.metric("Total Sales", f"{filtered['order_value'].sum():,.0f}")

# Sales chart
st.subheader("Sales by Region")
if filtered.empty:
    st.warning("No data for the selected region(s).")
else:
    sales = filtered.groupby("region")["order_value"].sum()
    st.bar_chart(sales)

    # Filtered data table
    st.subheader("Filtered Data")
    st.dataframe(filtered, width="stretch")