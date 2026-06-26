import numpy as np

print("=== Task 1: Row Broadcasting ===")
matrix2d = np.random.randint(1, 10, size=(3, 3))
row_vector = np.array([10, 20, 30]) # Shape (3,)
print("2D Array:\n", matrix2d)
print("1D Row Vector:", row_vector)

# Adds the vector to every row automatically
row_broadcast = matrix2d + row_vector
print("\nResult of Row Addition:\n", row_broadcast)


print("\n=== Task 2: Column Broadcasting ===")
matrix4x4 = np.random.randint(1, 10, size=(4, 4))
col_vector = np.array([1, 2, 3, 4]) # Shape (4,)
print("2D Array:\n", matrix4x4)
print("1D Column Vector:", col_vector)

# To subtract column-wise, we reshape the 1D vector to (4, 1) so it lines up vertically
col_broadcast = matrix4x4 - col_vector.reshape(4, 1)
print("\nResult of Column Subtraction:\n", col_broadcast)