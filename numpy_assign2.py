import numpy as np

print("=== Task 1: Sub-array Extraction ===")
# Create a 6x6 array from 1 to 36
arr2 = np.arange(1, 37).reshape(6, 6)
print("Original 6x6 Array:\n", arr2)

# Extract 3rd to 5th rows (indices 2:5) and 2nd to 4th columns (indices 1:4)
# Note: Slicing stops right before the upper bound index
sub_arr = arr2[2:5, 1:4]
print("\nExtracted Sub-array (3rd-5th rows, 2nd-4th columns):\n", sub_arr)


print("\n=== Task 2: Border Elements Extraction ===")
# Create a 5x5 array with random integers
border_arr = np.random.randint(1, 10, size=(5, 5))
print("Original 5x5 Array:\n", border_arr)

# Create a boolean mask where True represents the borders
mask = np.ones((5, 5), dtype=bool)
mask[1:-1, 1:-1] = False  # Set the internal 3x3 core to False

print("\nExtracted Border Elements:\n", border_arr[mask])