import pandas as pd
import numpy as np

print("=== Task 1: Mapping Custom Functions Global ===")
df1 = pd.DataFrame(np.random.randint(5, 15, size=(5, 3)), columns=['X', 'Y', 'Z'])
print("Original Matrix:\n", df1)

# Function to double inputs
def double_value(val):
    return val * 2

# map() applies element-wise across the entire matrix structure
df1_doubled = df1.map(double_value)
print("\nDataFrame Values Flipped/Doubled:\n", df1_doubled)


print("\n=== Task 2: Vector Row-wise Lambda Mapping ===")
df2 = pd.DataFrame(np.random.randint(1, 10, size=(6, 3)), columns=['A', 'B', 'C'])
print("Original DataFrame:\n", df2)

# Compute row sum using a lambda applied on axis=1
df2['Row_Sum'] = df2.apply(lambda row: row['A'] + row['B'] + row['C'], axis=1)
print("\nDataFrame with Row-Sum Column Installed:\n", df2)