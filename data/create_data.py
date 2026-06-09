import pandas as pd
import numpy as np
import os

# Set seed so data is consistent every time
np.random.seed(42)

# Date range - 2 years of daily sales
dates = pd.date_range(start='2023-01-01', end='2024-12-31', freq='D')

# Products and categories
products = {
    'Mobile Phone': 'Electronics',
    'Laptop': 'Electronics',
    'T-Shirt': 'Clothing',
    'Jeans': 'Clothing',
    'Rice (5kg)': 'Groceries',
    'Cooking Oil': 'Groceries',
    'Headphones': 'Electronics',
    'Sneakers': 'Clothing'
}

# Regions
regions = ['North', 'South', 'East', 'West']

# Price list
prices = {
    'Mobile Phone': 15000,
    'Laptop': 45000,
    'T-Shirt': 599,
    'Jeans': 1299,
    'Rice (5kg)': 350,
    'Cooking Oil': 180,
    'Headphones': 2500,
    'Sneakers': 2999
}

# Generate records
records = []

for date in dates:
    # Each day generate 5 to 10 random sales
    num_sales = np.random.randint(5, 11)
    for _ in range(num_sales):
        product = np.random.choice(list(products.keys()))
        region = np.random.choice(regions)
        
        # Add seasonal effect - more sales in Oct, Nov, Dec
        if date.month in [10, 11, 12]:
            units = np.random.randint(5, 20)
        elif date.month in [6, 7]:
            units = np.random.randint(1, 6)
        else:
            units = np.random.randint(2, 10)
        
        price = prices[product]
        revenue = price * units
        
        records.append({
            'Date': date,
            'Product': product,
            'Category': products[product],
            'Region': region,
            'Units_Sold': units,
            'Price_Per_Unit': price,
            'Revenue': revenue
        })

# Create dataframe
df = pd.DataFrame(records)

# Save to CSV
os.makedirs('data', exist_ok=True)
df.to_csv('data/sales_data.csv', index=False)

print("Dataset created successfully!")
print(f"Total records: {len(df)}")
print(f"\nFirst 5 rows:")
print(df.head())
print(f"\nColumns: {list(df.columns)}")
print(df.isnull().sum())
print(df.dtypes)
print(df.describe)