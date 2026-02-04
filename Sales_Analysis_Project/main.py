from scripts.data_loader import load_data
from scripts.kpi import total_revenue, average_order_value, top_regions
from scripts.analysis import top_products, monthly_sales
from scripts.visualization import plot_top_products, plot_monthly_sales

df = load_data("data/sales.csv")

# KPIs
revenue = total_revenue(df)
aov = average_order_value(df)
regions = top_regions(df)

# Analysis
products = top_products(df)
monthly = monthly_sales(df)

# Visuals
plot_top_products(products)
plot_monthly_sales(monthly)

# Export summary
with open("outputs/summary.txt", "w") as f:
    f.write(f"Total Revenue: {revenue}\n")
    f.write(f"Average Order Value: {aov}\n\n")
    f.write("Top Regions:\n")
    f.write(regions.to_string())
