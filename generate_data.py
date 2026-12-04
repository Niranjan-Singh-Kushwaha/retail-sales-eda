import pandas as pd
import random
from datetime import datetime, timedelta

random.seed(42)

categories = {
    "Electronics": ["Wireless Mouse", "USB-C Hub", "Bluetooth Earbuds", "Laptop Stand"],
    "Stationery": ["Notebook Pack", "Gel Pen Set", "Desk Organizer", "Whiteboard Marker"],
    "Electricals": ["LED Bulb 9W", "Extension Board", "Smart Plug", "Surge Protector"],
}

cities = ["Patna", "Varanasi", "Lucknow", "Ranchi", "Prayagraj"]
payment_modes = ["UPI", "Cash", "Debit Card", "Credit Card"]

rows = []
start_date = datetime(2026, 1, 1)

for i in range(1, 501):
    cat = random.choice(list(categories.keys()))
    product = random.choice(categories[cat])
    qty = random.randint(1, 10)
    unit_price = {
        "Wireless Mouse": 499, "USB-C Hub": 899, "Bluetooth Earbuds": 1499, "Laptop Stand": 799,
        "Notebook Pack": 180, "Gel Pen Set": 120, "Desk Organizer": 350, "Whiteboard Marker": 90,
        "LED Bulb 9W": 110, "Extension Board": 450, "Smart Plug": 699, "Surge Protector": 550
    }[product]
    
    order_date = (start_date + timedelta(days=random.randint(0, 300))).strftime("%Y-%m-%d")
    city = random.choice(cities)
    pay = random.choice(payment_modes)
    
    # Introduce ~5% missing values intentionally for data cleaning demonstration
    if random.random() < 0.05:
        city = None
    if random.random() < 0.04:
        qty = None

    rows.append([f"ORD-{1000+i}", order_date, cat, product, qty, unit_price, city, pay])

df = pd.DataFrame(rows, columns=[
    "Order_ID", "Order_Date", "Category", "Product", "Quantity", "Unit_Price", "City", "Payment_Mode"
])

# Add 10 duplicate rows intentionally
df = pd.concat([df, df.sample(10, random_state=42)], ignore_index=True)

df.to_csv("retail_sales_raw.csv", index=False)
print("Dataset created: retail_sales_raw.csv with", len(df), "rows.")