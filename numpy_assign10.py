import numpy as np
import numpy.ma as ma  # Import the Masked Array module

print("=== Task 1: Value Capping Mask ===")
raw_arr1 = np.random.randint(1, 20, size=(4, 4))
print("Raw Array:\n", raw_arr1)

# Mask items strictly greater than 10
masked_arr1 = ma.masked_greater(raw_arr1, 10)
print("\nMasked Array:\n", masked_arr1)
print("\nSum of Unmasked Elements Only:", masked_arr1.sum())


print("\n=== Task 2: Diagonal Masking and Imputation ===")
raw_arr2 = np.random.randint(1, 10, size=(3, 3)).astype(float)
print("Raw 3x3 Array:\n", raw_arr2)

# Build a blank mask and set the main diagonal coordinates to True
diag_mask = np.zeros((3, 3), dtype=bool)
np.fill_diagonal(diag_mask, True)

# Create the masked array
masked_arr2 = ma.array(raw_arr2, mask=diag_mask)
print("\nMasked Array (Diagonal Hidden):\n", masked_arr2)

# Compute the mean calculation ignoring masked elements
unmasked_mean = masked_arr2.mean()
print(f"\nMean of Unmasked Elements: {unmasked_mean:.2f}")

# Impute (fill) the hidden elements with the calculated unmasked mean
filled_arr = masked_arr2.filled(unmasked_mean)
print("\nFinal Filled Array:\n", np.round(filled_arr, 2))