import pandas as pd
import random

rows = 500000  # 1 lakh rows (large file)

categories = ["Electronics", "Furniture", "Home Appliances"]
regions = ["North", "South", "East", "West"]
status_list = ["Shipped", "Delivered", "Cancelled"]

data = []

for i in range(rows):

    units = random.randint(10, 200)
    price = random.randint(100, 1500)
    revenue = units * price

    data.append([
        "2026-03-01",
        random.choice(categories),
        random.choice(regions),
        units,
        price,
        revenue,
        random.choice(status_list)
    ])

df = pd.DataFrame(data, columns=[
    "Date",
    "Product_Category",
    "Region",
    "Units_Sold",
    "Unit_Price",
    "Revenue",
    "Status"
])

df.to_csv("large_sales.csv", index=False)

print("Large CSV generated successfully!")