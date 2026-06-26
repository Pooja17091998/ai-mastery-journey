import numpy as np

print("=== Task 1: Element-wise Arithmetic ===")
A = np.random.randint(1, 10, size=(3, 4))
B = np.random.randint(1, 10, size=(3, 4))
print("Array A:\n", A)
print("Array B:\n", B)

print("\nElement-wise Addition (A + B):\n", A + B)
print("Element-wise Subtraction (A - B):\n", A - B)
print("Element-wise Multiplication (A * B):\n", A * B)
print("Element-wise Division (A / B):\n", np.round(A / B, 2))


print("\n=== Task 2: Row-wise and Column-wise Sums ===")
matrix3 = np.arange(1, 17).reshape(4, 4)
print("Matrix:\n", matrix3)

# axis=1 sums across rows, axis=0 sums across columns
print("\nRow-wise Sums:", np.sum(matrix3, axis=1))
print("Column-wise Sums:", np.sum(matrix3, axis=0))