import pandas as pd

# ---------- Step 2: Open the dataset ----------
df = pd.read_csv("data/orders_raw.csv")

print("First five rows:")
print(df.head())

print("\nShape:", df.shape)

print("\nColumn names:")
print(list(df.columns))

print("\nData types:")
print(df.dtypes)

# ---------- Step 3: Check data quality ----------
print("\nMissing values per column:")
print(df.isna().sum())

print("\nNumber of duplicate rows:", df.duplicated().sum())
print("Duplicate rows:")
print(df[df.duplicated(keep=False)])

print("\nUnique values in region:")
print(df["region"].unique())

print("\nUnique values in category:")
print(df["category"].unique())

# ---------- Step 4: Clean the columns ----------
# Create a copy so the original df stays unchanged
df_clean = df.copy()

# Remove extra spaces and make capitalisation consistent
df_clean["region"] = df_clean["region"].str.strip().str.title()
df_clean["category"] = df_clean["category"].str.strip().str.title()

# Convert order_date to datetime
df_clean["order_date"] = pd.to_datetime(df_clean["order_date"], errors="coerce")

# Convert these columns to numeric values
for col in ["quantity", "unit_price", "order_value"]:
    df_clean[col] = pd.to_numeric(df_clean[col], errors="coerce")

# Check the results
print("\nRegions after cleaning:", df_clean["region"].unique())
print("Categories after cleaning:", df_clean["category"].unique())
print("\nData types after cleaning:")
print(df_clean.dtypes)
print("\nMissing values after cleaning:")
print(df_clean.isna().sum())