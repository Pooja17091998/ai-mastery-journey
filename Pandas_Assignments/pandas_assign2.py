import pandas as pd
import numpy as np

print("=== Task 1: Mathematical Column Creation ===")
df1 = pd.DataFrame(np.random.randint(1, 10, size=(5, 3)), columns=['A', 'B', 'C'])
print("Original DataFrame:\n", df1)

# Create a column that is the product of the first two columns
df1['A_times_B'] = df1['A'] * df1['B']
print("\nAfter adding Product Column:\n", df1)


print("\n=== Task 2: Row and Column Summation ===")
df2 = pd.DataFrame(np.random.randint(1, 10, size=(4, 3)), columns=['X', 'Y', 'Z'])
print("DataFrame:\n", df2)

# axis=1 sums rows, axis=0 sums columns
print("\nRow-wise Sums:\n", df2.sum(axis=1))
print("\nColumn-wise Sums:\n", df2.sum(axis=0))