# Order Insights Assignment

This project cleans a raw orders dataset, explores it with pandas, draws charts with Seaborn and Matplotlib, and shows the results in a Streamlit dashboard.

## Project Structure

```
order_insights_assignment/
├── data/
│   ├── orders_raw.csv          # original raw data (never changed)
│   └── orders_clean.csv        # cleaned data
├── output/
│   └── data_quality_report.csv # rows before, after and removed
├── charts/
│   ├── histogram_order_value.png
│   ├── bar_sales_by_region.png
│   └── scatter_value_vs_delivery.png
dashboard_screenshots/
│   ├── dashboard_screenshot1.png
│   ├── dashboard_screenshot2.png  
├── explore.py                  # steps 2 and 3: open the data, check quality
├── clean_columns.py            # step 4: clean the columns
├── remove_invalid.py           # step 5: remove invalid records
├── cleaning.py                 # steps 6 and 7: clean_orders() function and quality report
├── explore_clean.py            # step 8: statistics, groupby, value_counts, crosstab
├── charts.py                   # step 9: three charts
├── app.py                      # step 10: Streamlit dashboard
├── requirements.txt
└── README.md
```

## How to Run

1. Create and activate a virtual environment, then install the packages:

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   python -m pip install -r requirements.txt
   ```

2. Clean the data and create the quality report:

   ```powershell
   python cleaning.py
   ```

3. Explore the cleaned data:

   ```powershell
   python explore_clean.py
   ```

4. Create the charts:

   ```powershell
   python charts.py
   ```

5. Start the dashboard:

   ```powershell
   python -m streamlit run app.py
   ```

## Data Quality Issues Found

1. **Inconsistent text in `region` and `category`.** The same value appeared in different forms, such as `"south "` with a trailing space and `home` in lowercase. This would split one region or category into several groups.
2. **Duplicate rows.** There were 3 exact duplicate orders (order IDs 10005, 10020 and 10043), which would inflate the order count and total sales.
3. **Missing and invalid values.**
   - `quantity` had 5 missing values, `delivery_days` had 7 and `status` had 3.
   - `unit_price` contained the text `"unknown"` and `order_date` contained text such as `"not_available"`, so they could not be used as numbers and dates.
   - 8 rows had an `order_value` of zero or below (for example -90 and -700).

## Cleaning Steps

The `clean_orders(df)` function in `cleaning.py` does the following:

- Works on a copy, so the raw data is never changed.
- Removes extra spaces and fixes capitalisation in `region` and `category`.
- Converts `order_date` to datetime and `quantity`, `unit_price` and `order_value` to numbers. Invalid values become missing.
- Removes duplicate rows.
- Removes rows missing essential details: `order_id`, `order_date`, `region`, `category`, `quantity`, `unit_price` or `order_value`.
- Keeps only rows where `quantity`, `unit_price` and `order_value` are greater than zero.
- Does **not** remove a row just because `delivery_days` (or `status`) is missing.

Rows with an unreadable `order_date` were removed because the order date was treated as an essential detail.

## Data Quality Report

| Metric | Value |
|---|---|
| Rows before cleaning | 223 |
| Rows after cleaning | 195 |
| Rows removed | 28 |

The report is saved in `output/data_quality_report.csv`.

## Key Findings

**Order value statistics**

| Statistic | Value |
|---|---|
| Mean | 359.77 |
| Median | 120.00 |
| Standard deviation | 601.79 |

The mean is much higher than the median because a few very large orders (up to 3,250) pull the average up. Most orders are small.

**Sales by region**

| Region | Total sales |
|---|---|
| West | 26,409 |
| North | 20,317 |
| South | 15,215 |
| East | 8,214 |

West has the highest sales and East has the lowest.

**Orders per category**

| Category | Orders |
|---|---|
| Home | 54 |
| Beauty | 49 |
| Fashion | 47 |
| Electronics | 45 |

**Region vs category**

| Region | Beauty | Electronics | Fashion | Home |
|---|---|---|---|---|
| East | 21 | 4 | 12 | 11 |
| North | 8 | 18 | 6 | 16 |
| South | 11 | 10 | 15 | 11 |
| West | 9 | 13 | 14 | 16 |

East orders mostly Beauty, while North orders mostly Electronics and Home.

## Charts

- `charts/histogram_order_value.png`: most orders have a low value, with a long tail of a few large orders.
- `charts/bar_sales_by_region.png`: total sales for each region.
- `charts/scatter_value_vs_delivery.png`: order value against delivery days. There is no clear pattern, so delivery time does not seem strongly related to order value.

## Dashboard

The Streamlit dashboard (`app.py`) uses `data/orders_clean.csv` and includes:

- A dashboard title
- A total-orders KPI (and total sales)
- A region filter in the sidebar
- A sales-by-region chart
- A filtered data table

Screenshot: `dashboard_screenshot/dashboard_screenshot1.png`
Screenshot: `dashboard_screenshot/dashboard_screenshot2.png`


## Tools Used

Python, pandas, matplotlib, seaborn and Streamlit.
