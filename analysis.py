import pandas as pd
import matplotlib.pyplot as plt

# 1. Load Raw Dataset
df = pd.read_csv("retail_sales_raw.csv")
print(f"Initial shape: {df.shape}")

# 2. Data Cleaning
# Remove duplicate orders
df = df.drop_duplicates(subset=["Order_ID"]).copy()

# Fill missing City values with 'Unknown' and drop rows with missing Quantity
df["City"] = df["City"].fillna("Unknown")
df = df.dropna(subset=["Quantity"])
df["Quantity"] = df["Quantity"].astype(int)

# Feature Engineering: Create Total_Sales and Month columns
df["Total_Sales"] = df["Quantity"] * df["Unit_Price"]
df["Order_Date"] = pd.to_datetime(df["Order_Date"])
df["Month"] = df["Order_Date"].dt.to_period("M").astype(str)

# Save cleaned dataset
df.to_csv("retail_sales_cleaned.csv", index=False)
print(f"Cleaned shape: {df.shape}")

# 3. Exploratory Data Analysis (KPIs)
total_revenue = df["Total_Sales"].sum()
avg_order_value = df["Total_Sales"].mean()
top_category = df.groupby("Category")["Total_Sales"].sum().idxmax()
top_payment = df["Payment_Mode"].value_counts().idxmax()

print("\n--- KEY BUSINESS METRICS ---")
print(f"Total Revenue: INR {total_revenue:,.2f}")
print(f"Average Order Value: INR {avg_order_value:,.2f}")
print(f"Top Revenue Category: {top_category}")
print(f"Most Used Payment Mode: {top_payment}")

# 4. Visualization 1: Revenue by Product Category
category_sales = df.groupby("Category")["Total_Sales"].sum().sort_values(ascending=False)

plt.figure(figsize=(8, 5))
bars = plt.bar(category_sales.index, category_sales.values, color=["#1f4e78", "#2e75b6", "#5b9bd5"])
plt.title("Total Revenue by Product Category (2026)", fontsize=13, fontweight="bold")
plt.xlabel("Category")
plt.ylabel("Revenue (INR)")
plt.grid(axis="y", linestyle="--", alpha=0.5)

for bar in bars:
    yval = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2, yval + 2000, f"₹{yval:,.0f}", ha="center", fontsize=10)

plt.tight_layout()
plt.savefig("revenue_by_category.png", dpi=150)
plt.close()

# 5. Visualization 2: Monthly Revenue Trend
monthly_sales = df.groupby("Month")["Total_Sales"].sum()

plt.figure(figsize=(10, 5))
plt.plot(monthly_sales.index, monthly_sales.values, marker="o", color="#1f4e78", linewidth=2)
plt.title("Monthly Sales Revenue Trend (2026)", fontsize=13, fontweight="bold")
plt.xlabel("Month")
plt.ylabel("Revenue (INR)")
plt.xticks(rotation=45)
plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig("monthly_sales_trend.png", dpi=150)
plt.close()

print("\nCharts saved: revenue_by_category.png and monthly_sales_trend.png")