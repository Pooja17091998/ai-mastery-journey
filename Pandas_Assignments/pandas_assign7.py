import pandas as pd
import numpy as np

print("=== Task 1: Hierarchical Slicing ===")
# Create a MultiIndex array system
arrays = [['West', 'West', 'East', 'East'], ['Store1', 'Store2', 'Store1', 'Store2']]
index = pd.MultiIndex.from_arrays(arrays, names=['Region', 'Store'])
df1 = pd.DataFrame(np.random.randint(100, 900, size=(4, 2)), index=index, columns=['Revenue', 'Profit'])
print("MultiIndex DataFrame:\n", df1)

# Extract only data relating to the 'West' region using label index (.loc)
print("\nSlicing for 'West' Region:\n", df1.loc['West'])


print("\n=== Task 2: MultiIndex Grouping ===")
# Generate a bigger hierarchical structure
categories = ['Electronics', 'Furniture']
sub_categories = ['Chairs', 'Tables', 'Phones', 'Laptops']
index_tuples = [('Electronics', 'Phones'), ('Electronics', 'Laptops'), ('Furniture', 'Chairs'), ('Furniture', 'Tables')]
multi_idx = pd.MultiIndex.from_tuples(index_tuples, names=['Category', 'SubCategory'])

df2 = pd.DataFrame(np.random.randint(10, 100, size=(4, 1)), index=multi_idx, columns=['UnitsSold'])
print("\nSales Inventory DataFrame:\n", df2)

# Sum up values at specific index levels using groupby
print("\nSum grouped by Category Level:\n", df2.groupby(level='Category').sum())
print("\nSum grouped by SubCategory Level:\n", df2.groupby(level='SubCategory').sum())