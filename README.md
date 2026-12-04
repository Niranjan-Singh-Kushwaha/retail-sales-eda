# Retail Sales & Customer Insights — Exploratory Data Analysis (EDA)

An end-to-end Python data analysis project exploring 500+ retail transactions across multiple product categories, cities, and payment modes.

## Project Workflow
1. **Data Generation & Ingestion (`generate_data.py`):** Created a structured retail dataset containing intentional duplicates and null entries.
2. **Data Cleaning & Feature Engineering (`analysis.py`):** Handled missing values, deduplicated order IDs, standardized date formats, and engineered `Total_Sales` and `Month` features.
3. **Exploratory Data Analysis & Visualization:** Computed key revenue metrics and generated visual reports using `pandas` and `matplotlib`.

## Key Findings
- **Electronics** generated the highest overall revenue share among all product categories.
- **UPI** was the most frequently used payment method across regional orders.

## Visualizations
![Revenue by Category](revenue_by_category.png)
![Monthly Sales Trend](monthly_sales_trend.png)

## Tech Stack
- **Language:** Python 3
- **Libraries:** Pandas, Matplotlib