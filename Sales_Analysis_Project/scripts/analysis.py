def top_products(df):
    return df.groupby('Product')['Revenue'].sum().sort_values(ascending=False)

def monthly_sales(df):
    df['Month'] = df['Date'].dt.month
    return df.groupby('Month')['Revenue'].sum()
