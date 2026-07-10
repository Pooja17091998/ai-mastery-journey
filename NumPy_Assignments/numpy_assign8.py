import numpy as np

print("=== Task 1: Fancy Indexing (Corners) ===")
fancy_arr = np.random.randint(10, 99, size=(5, 5))
print("Original 5x5 Array:\n", fancy_arr)

# Corner coordinates: (0,0), (0,4), (4,0), (4,4)
row_indices = [0, 0, 4, 4]
col_indices = [0, 4, 0, 4]
corners = fancy_arr[row_indices, col_indices]

# We reshape the 4 elements into a 2x2 presentation
print("\nExtracted Corners:\n", corners.reshape(2, 2))


print("\n=== Task 2: Boolean Indexing (Clipping) ===")
bool_arr = np.random.randint(1, 20, size=(4, 4))
print("Original Array:\n", bool_arr)

# Locate elements > 10 and replace them with 10
bool_arr[bool_arr > 10] = 10
print("\nModified Array (Capped values > 10 to 10):\n", bool_arr)