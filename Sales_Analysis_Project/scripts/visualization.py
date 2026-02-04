import matplotlib.pyplot as plt

def plot_top_products(data):
    plt.figure(figsize=(8,5))
    plt.barh(data.index, data.values)
    plt.title("Top Products by Revenue")
    plt.tight_layout()
    plt.savefig("outputs/plots/top_products.png")
    plt.show()

def plot_monthly_sales(data):
    plt.figure(figsize=(8,5))
    plt.plot(data.index, data.values, marker='o')
    plt.title("Monthly Sales Trend")
    plt.xlabel("Month")
    plt.ylabel("Revenue")
    plt.tight_layout()
    plt.savefig("outputs/plots/monthly_sales.png")
    plt.show()
