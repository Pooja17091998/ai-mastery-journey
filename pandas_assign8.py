import pandas as pd
import numpy as np

print("=== Task 1: Category Tracking Pivot ===")
df1 = pd.DataFrame({
    'Date': pd.date_range(start='2026-06-01', periods=6, freq='D').repeat(2),
    'Category': ['Food', 'Clothing'] * 6,
    'Value': np.random.randint(20, 100, size=12)
})
print("Raw Event Stream Data:\n", df1.head(4))

# Generate the pivot table matrix
pivot1 = df1.pivot_table(values='Value', index='Date', columns='Category', aggfunc='sum')
print("\nPivot Table Result (Sum of Values):\n", pivot1)


print("\n=== Task 2: Revenue Matrix ===")
df2 = pd.DataFrame({
    'Year': [2024, 2024, 2025, 2025] * 2,
    'Quarter': ['Q1', 'Q2', 'Q1', 'Q2', 'Q3', 'Q4', 'Q3', 'Q4'],
    'Revenue': np.random.randint(50000, 150000, size=8)
})

# Pivot matching Year vs Quarters to compute average revenue
pivot2 = df2.pivot_table(values='Revenue', index='Year', columns='Quarter', aggfunc='mean')
print("\nFinancial Revenue Pivot Table (Mean):\n", pivot2)