# Step 3: data quality checks
import pandas as pd

df = pd.read_csv("data/orders_raw.csv")

# Missing values in each column
print("\nMissing values per column:")
print(df.isna().sum())

# Duplicate rows
print("\nNumber of duplicate rows:", df.duplicated().sum())
print("Duplicate rows:")
print(df[df.duplicated(keep=False)])

# Unique values in region and category
print("\nUnique values in region:")
print(df["region"].unique())

print("\nUnique values in category:")
print(df["category"].unique())