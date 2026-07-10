import pandas as pd
import numpy as np

print("=== Task 1: Mean Imputation ===")
df1 = pd.DataFrame(np.random.randint(1, 20, size=(5, 3)), columns=['A', 'B', 'C']).astype(float)
# Introduce NaN values using .iloc
df1.iloc[1, 0] = np.nan
df1.iloc[3, 2] = np.nan
print("DataFrame with NaNs:\n", df1)

# Fill NaNs with the mean of their respective columns
df1_filled = df1.fillna(df1.mean())
print("\nAfter Mean Imputation:\n", df1_filled)


print("\n=== Task 2: Dropping Incomplete Rows ===")
df2 = pd.DataFrame(np.random.randint(1, 20, size=(6, 4)), columns=['W', 'X', 'Y', 'Z']).astype(float)
df2.iloc[2, 1] = np.nan
df2.iloc[4, 3] = np.nan
print("Original DataFrame:\n", df2)

# Drop any row containing at least one NaN
df2_dropped = df2.dropna()
print("\nAfter Dropping Rows with NaNs:\n", df2_dropped)