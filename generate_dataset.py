import pandas as pd
import random
from datetime import datetime, timedelta
import os

# -----------------------------
# Configuration
# -----------------------------
NUM_RECORDS = 2000

regions = ["North", "South", "East", "West"]

stores = {
    "North": ["Delhi Mart", "Punjab Store"],
    "South": ["Bangalore Hub", "Chennai Market"],
    "East": ["Kolkata Retail", "Assam Outlet"],
    "West": ["Mumbai Center", "Ahmedabad Shop"]
}

products = {
    "Juices": [
        ("Orange Juice", 120),
        ("Apple Juice", 110),
        ("Mango Juice", 130)
    ],
    "Tea": [
        ("Green Tea", 180),
        ("Black Tea", 150)
    ],
    "Coffee": [
        ("Instant Coffee", 250),
        ("Cold Coffee", 170)
    ],
    "Soft Drinks": [
        ("Cola", 60),
        ("Lemon Soda", 55)
    ],
    "Energy Drinks": [
        ("Power Boost", 150),
        ("Energy Max", 170)
    ]
}

start_date = datetime(2025, 1, 1)

rows = []

for i in range(1, NUM_RECORDS + 1):

    date = start_date + timedelta(days=random.randint(0, 364))

    region = random.choice(regions)

    store = random.choice(stores[region])

    category = random.choice(list(products.keys()))

    product, price = random.choice(products[category])

    promotion = random.choice(["Yes", "No"])

    if promotion == "Yes":
        discount = random.choice([10, 15, 20, 25])
        units = random.randint(80, 200)
    else:
        discount = 0
        units = random.randint(20, 120)

    inventory_before = random.randint(400, 1000)

    inventory_after = inventory_before - units

    sales = units * price * (1 - discount / 100)

    rows.append([
        i,
        date.strftime("%Y-%m-%d"),
        region,
        store,
        category,
        product,
        promotion,
        discount,
        units,
        price,
        round(sales, 2),
        inventory_before,
        inventory_after
    ])

columns = [
    "OrderID",
    "Date",
    "Region",
    "Store",
    "Category",
    "Product",
    "Promotion",
    "Discount",
    "UnitsSold",
    "UnitPrice",
    "SalesAmount",
    "InventoryBefore",
    "InventoryAfter"
]

df = pd.DataFrame(rows, columns=columns)

os.makedirs("data", exist_ok=True)

df.to_csv("data/sales_data.csv", index=False)

print(df.head())

print("\nDataset Created Successfully!")
print("Rows:", len(df))