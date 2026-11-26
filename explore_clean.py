import pandas as pd

# Load the cleaned data
df = pd.read_csv("data/orders_clean.csv")

# ---------- Mean, median and standard deviation of order_value ----------
print("Order value statistics:")
print("Mean:  ", round(df["order_value"].mean(), 2))
print("Median:", df["order_value"].median())
print("Std:   ", round(df["order_value"].std(), 2))

# ---------- Sales by region (groupby) ----------
sales_by_region = df.groupby("region")["order_value"].sum().sort_values(ascending=False)
print("\nSales by region:")
print(sales_by_region)

# ---------- Category counts (value_counts) ----------
print("\nOrders per category:")
print(df["category"].value_counts())

# ---------- Region versus category (crosstab) ----------
print("\nRegion vs category:")
print(pd.crosstab(df["region"], df["category"]))