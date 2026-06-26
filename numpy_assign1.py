import numpy as np

print("=== Task 1: Column Manipulation ===")
# Generate a 5x5 array with integers between 1 and 20 (21 is exclusive)
arr1 = np.random.randint(1, 21, size=(5, 5))
print("Original Array:\n", arr1)

# Replace all elements in the 3rd column (index 2) with 1
arr1[:, 2] = 1
print("\nModified Array (3rd column replaced with 1):\n", arr1)


print("\n=== Task 2: Diagonal Manipulation ===")
# Create a 4x4 array with values from 1 to 16
matrix1 = np.arange(1, 17).reshape(4, 4)
print("Original 4x4 Matrix:\n", matrix1)

# Replace main diagonal elements with 0
np.fill_diagonal(matrix1, 0)
print("\nModified Matrix (Diagonal replaced with 0):\n", matrix1)