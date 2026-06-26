import numpy as np

print("=== Task 1: Matrix Inversion & Eigenvalues ===")
M = np.array([[2, 1, 0], 
              [1, 3, 1], 
              [0, 1, 2]], dtype=float)
print("Matrix M:\n", M)

det = np.linalg.det(M)
print(f"\nDeterminant: {det:.2f}")

if det != 0:
    print("Inverse Matrix:\n", np.linalg.inv(M))
else:
    print("Matrix is singular and cannot be inverted.")

eigenvalues, _ = np.linalg.eig(M)
print("\nEigenvalues:", np.round(eigenvalues, 2))


print("\n=== Task 2: Matrix Multiplication (Dot Product) ===")
X = np.random.randint(1, 5, size=(2, 3))
Y = np.random.randint(1, 5, size=(3, 2))
print("Matrix X (2x3):\n", X)
print("Matrix Y (3x2):\n", Y)

# Use '@' operator or np.dot() for true matrix multiplication
result = X @ Y
print("\nMatrix Multiplication Result (2x2):\n", result)