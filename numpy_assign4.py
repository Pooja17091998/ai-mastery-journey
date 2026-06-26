import numpy as np

print("=== Task 1: Summary Statistics ===")
stat_arr = np.random.randint(1, 100, size=(5, 5))
print("Array:\n", stat_arr)

print(f"\nMean: {np.mean(stat_arr):.2f}")
print(f"Median: {np.median(stat_arr)}")
print(f"Standard Deviation: {np.std(stat_arr):.2f}")
print(f"Variance: {np.var(stat_arr):.2f}")


print("\n=== Task 2: Normalization (Z-score) ===")
norm_arr = np.arange(1, 10, dtype=float).reshape(3, 3)
print("Original Array:\n", norm_arr)

# Formula: (X - Mean) / StdDev
mean = np.mean(norm_arr)
std = np.std(norm_arr)
normalized = (norm_arr - mean) / std

print("\nNormalized Array (Mean = 0, Std = 1):\n", np.round(normalized, 2))