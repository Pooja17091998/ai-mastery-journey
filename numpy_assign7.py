import numpy as np

print("=== Task 1: Basic Reshaping ===")
grid = np.arange(1, 10).reshape(3, 3)
print("Original (3x3):\n", grid)

row_shape = grid.reshape(1, 9)
print("\nReshaped to (1, 9):\n", row_shape)

col_shape = grid.reshape(9, 1)
print("\nReshaped to (9, 1):\n", col_shape)


print("\n=== Task 2: Flattening and Reconstructing ===")
rand_grid = np.random.randint(1, 100, size=(5, 5))
print("Original (5, 5):\n", rand_grid)

flat = rand_grid.flatten()
print("\nFlattened Array (1D):\n", flat)

reconstructed = flat.reshape(5, 5)
print("\nReconstructed Back to (5, 5):\n", reconstructed)