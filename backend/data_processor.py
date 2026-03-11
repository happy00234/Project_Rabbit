import pandas as pd

def process_large_csv(file_path):

    total_revenue = 0
    total_units = 0
    cancelled_orders = 0

    category_revenue = {}
    region_revenue = {}

    chunks = pd.read_csv(file_path, chunksize=10000)

    for chunk in chunks:

        total_revenue += chunk["Revenue"].sum()
        total_units += chunk["Units_Sold"].sum()

        cancelled_orders += (chunk["Status"] == "Cancelled").sum()

        # Category revenue aggregation
        for category, value in chunk.groupby("Product_Category")["Revenue"].sum().items():
            category_revenue[category] = category_revenue.get(category, 0) + value

        # Region revenue aggregation
        for region, value in chunk.groupby("Region")["Revenue"].sum().items():
            region_revenue[region] = region_revenue.get(region, 0) + value


    top_category = max(category_revenue, key=category_revenue.get)
    top_region = max(region_revenue, key=region_revenue.get)

    insights = {
        "total_revenue": float(total_revenue),
        "total_units_sold": int(total_units),
        "cancelled_orders": int(cancelled_orders),
        "top_category": top_category,
        "top_region": top_region
    }

    return insights