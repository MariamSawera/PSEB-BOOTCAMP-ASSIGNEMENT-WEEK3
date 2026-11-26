import pandas as pd

# Load the raw data
df = pd.read_csv("data/orders_raw.csv")

# ---------- Step 4 (repeated so this file runs on its own) ----------
df_clean = df.copy()
df_clean["region"] = df_clean["region"].str.strip().str.title()
df_clean["category"] = df_clean["category"].str.strip().str.title()
df_clean["order_date"] = pd.to_datetime(df_clean["order_date"], errors="coerce")
for col in ["quantity", "unit_price", "order_value"]:
    df_clean[col] = pd.to_numeric(df_clean[col], errors="coerce")

print("Rows before step 5:", len(df_clean))

# ---------- Step 5: Remove invalid records ----------

# 1. Remove duplicate rows
df_clean = df_clean.drop_duplicates()
print("After removing duplicates:", len(df_clean))

# 2. Remove records missing essential order details
#    (delivery_days and status are NOT in this list, so they are allowed to be missing)
essential_columns = ["order_id", "order_date", "region", "category",
                     "quantity", "unit_price", "order_value"]
df_clean = df_clean.dropna(subset=essential_columns)
print("After removing missing essential details:", len(df_clean))

# 3. Keep only records where quantity, unit_price and order_value are greater than zero
df_clean = df_clean[
    (df_clean["quantity"] > 0)
    & (df_clean["unit_price"] > 0)
    & (df_clean["order_value"] > 0)
]
print("After keeping only values greater than zero:", len(df_clean))

# Reset the row numbers
df_clean = df_clean.reset_index(drop=True)

# Check the results
print("\nFinal rows:", len(df_clean))
print("\nMissing values after step 5:")
print(df_clean.isna().sum())