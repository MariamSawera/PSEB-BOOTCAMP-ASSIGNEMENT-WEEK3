import pandas as pd


def clean_orders(df):
    """Clean the raw orders data and return the cleaned DataFrame."""

    # Work on a copy so the original df stays unchanged
    df = df.copy()

    # Step 4: clean the columns
    df["region"] = df["region"].str.strip().str.title()
    df["category"] = df["category"].str.strip().str.title()
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    for col in ["quantity", "unit_price", "order_value"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Step 5: remove invalid records
    df = df.drop_duplicates()

    essential_columns = ["order_id", "order_date", "region", "category",
                         "quantity", "unit_price", "order_value"]
    df = df.dropna(subset=essential_columns)  # delivery_days is allowed to be missing

    df = df[
        (df["quantity"] > 0)
        & (df["unit_price"] > 0)
        & (df["order_value"] > 0)
    ]

    return df.reset_index(drop=True)


# Test the function using the raw dataset
# if __name__ == "__main__":
#     raw_df = pd.read_csv("data/orders_raw.csv")
#     cleaned_df = clean_orders(raw_df)

#     print("Rows in raw data:    ", len(raw_df))
#     print("Rows in cleaned data:", len(cleaned_df))
#     print("\nRegions:", cleaned_df["region"].unique())
#     print("Categories:", cleaned_df["category"].unique())
#     print("\nData types:")
#     print(cleaned_df.dtypes)
#     print("\nMissing values:")
#     print(cleaned_df.isna().sum())


# Test the function, save the cleaned data and create the quality report
if __name__ == "__main__":
    raw_df = pd.read_csv("data/orders_raw.csv")
    cleaned_df = clean_orders(raw_df)

    # Save the cleaned data (the dashboard will use this file later)
    cleaned_df.to_csv("data/orders_clean.csv", index=False)

    # Step 7: data quality report
    report = pd.DataFrame({
        "metric": ["rows_before_cleaning", "rows_after_cleaning", "rows_removed"],
        "value": [len(raw_df), len(cleaned_df), len(raw_df) - len(cleaned_df)],
    })
    report.to_csv("output/data_quality_report.csv", index=False)

    print(report)