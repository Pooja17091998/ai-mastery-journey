import pandas as pd
import numpy as np

print("=== Task 1: Monthly Resampling ===")
# Create a daily datetime index for 100 days starting in 2026
dates1 = pd.date_range(start='2026-01-01', periods=100, freq='D')
df1 = pd.DataFrame(np.random.randint(10, 50, size=(100, 1)), index=dates1, columns=['Metric'])

# Resample to calendar month end ('ME') and compute the mean
monthly_mean = df1.resample('ME').mean()
print("Monthly Mean Resampled Data:\n", monthly_mean)


print("\n=== Task 2: Rolling Window Statistics ===")
# Complete calendar year index for 2021
dates2 = pd.date_range(start='2021-01-01', end='2021-12-31', freq='D')
df2 = pd.DataFrame(np.random.randint(100, 500, size=(len(dates2), 1)), index=dates2, columns=['Sales'])

# 7-day rolling mean calculation
df2['7_Day_Rolling_Avg'] = df2['Sales'].rolling(window=7).mean()
print("Rolling Window Snippet (First 15 rows):\n", df2.head(15))