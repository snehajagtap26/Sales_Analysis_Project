def total_revenue(df):
    return df['Revenue'].sum()

def average_order_value(df):
    return df.groupby('OrderID')['Revenue'].sum().mean()

def top_regions(df):
    return df.groupby('Region')['Revenue'].sum().sort_values(ascending=False)
