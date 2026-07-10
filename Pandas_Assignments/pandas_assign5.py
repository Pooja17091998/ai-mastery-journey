import pandas as pd

print("=== Task 1: Database-style Merge ===")
left_df = pd.DataFrame({'Emp_ID': [1, 2, 3, 4], 'Name': ['Alice', 'Bob', 'Charlie', 'David']})
right_df = pd.DataFrame({'Emp_ID': [3, 4, 5, 6], 'Salary': [70000, 80000, 90000, 85000]})
print("Left DF:\n", left_df)
print("\nRight DF:\n", right_df)

# Perform an inner merge on the common column 'Emp_ID'
merged = pd.merge(left_df, right_df, on='Emp_ID', how='inner')
print("\nMerged DataFrame (Inner Join):\n", merged)


print("\n=== Task 2: Concatenation (Rows vs Columns) ===")
df_a = pd.DataFrame({'Col1': [1, 2], 'Col2': [3, 4]})
df_b = pd.DataFrame({'Col3': [5, 6], 'Col4': [7, 8]})

# Concatenate along rows (axis=0)
concat_rows = pd.concat([df_a, df_b], axis=0, sort=False)
print("\nConcatenated along Rows (axis=0):\n", concat_rows)

# Concatenate along columns (axis=1)
concat_cols = pd.concat([df_a, df_b], axis=1)
print("\nConcatenated along Columns (axis=1):\n", concat_cols)