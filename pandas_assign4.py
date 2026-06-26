import pandas as pd
import numpy as np

print("=== Task 1: Single Aggregation ===")
categories = ['A', 'B', 'C']
df1 = pd.DataFrame({
    'Category': np.random.choice(categories, size=10),
    'Value': np.random.randint(10, 100, size=10)
})
print("Original Dataset:\n", df1)

# Group and compute multiple metrics using .agg()
grouped1 = df1.groupby('Category')['Value'].agg(['sum', 'mean'])
print("\nGrouped Metrics (Sum & Mean):\n", grouped1)


print("\n=== Task 2: Sales Grouping ===")
products = ['Laptop', 'Phone', 'Tablet']
sales_cats = ['Electronics', 'Mobile', 'Electronics']
df2 = pd.DataFrame({
    'Product': np.random.choice(products, size=8),
    'Category': np.random.choice(sales_cats, size=8),
    'Sales': np.random.randint(100, 1000, size=8)
})
print("Sales Data:\n", df2)

# Compute total sales per category
total_sales = df2.groupby('Category')['Sales'].sum().reset_index()
print("\nTotal Sales per Category:\n", total_sales)