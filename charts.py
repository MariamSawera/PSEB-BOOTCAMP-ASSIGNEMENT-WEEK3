import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the cleaned data
df = pd.read_csv("data/orders_clean.csv")
sns.set_theme(style="whitegrid")

# ---------- Chart 1: Histogram of order values ----------
plt.figure(figsize=(8, 5))
sns.histplot(data=df, x="order_value", bins=20)
plt.title("Distribution of Order Values")
plt.xlabel("Order Value")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/histogram_order_value.png", dpi=150)
plt.close()

# ---------- Chart 2: Bar chart of sales by region ----------
sales_by_region = (
    df.groupby("region")["order_value"].sum().sort_values(ascending=False).reset_index()
)
plt.figure(figsize=(8, 5))
sns.barplot(data=sales_by_region, x="region", y="order_value")
plt.title("Total Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("charts/bar_sales_by_region.png", dpi=150)
plt.close()

# ---------- Chart 3: Scatter plot of order value vs delivery days ----------
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="delivery_days", y="order_value")
plt.title("Order Value vs Delivery Days")
plt.xlabel("Delivery Days")
plt.ylabel("Order Value")
plt.tight_layout()
plt.savefig("charts/scatter_value_vs_delivery.png", dpi=150)
plt.close()

print("Charts saved in the charts folder")