import pandas as pd
import numpy as np

print("=== Task 1: Setting Column as Index ===")
# Generate a 6x4 matrix of random integers
data1 = np.random.randint(1, 100, size=(6, 4))
df1 = pd.DataFrame(data1, columns=['Col1', 'Col2', 'Col3', 'Col4'])
print("Original DataFrame:\n", df1)

# Set the first column as the index
df1_indexed = df1.set_index('Col1')
print("\nDataFrame with 'Col1' as Index:\n", df1_indexed)


print("\n=== Task 2: Label-Based Access (loc) ===")
data2 = np.random.randint(10, 50, size=(3, 3))
df2 = pd.DataFrame(data2, columns=['A', 'B', 'C'], index=['X', 'Y', 'Z'])
print("DataFrame:\n", df2)

# Access row 'Y', column 'B' using .loc
val = df2.loc['Y', 'B']
print(f"\nElement at row 'Y', column 'B' is: {val}")