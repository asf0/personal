import numpy as np

A = np.array([[1, 1],[2, 1]])
B = np.array([[2, 1],[1, 1]])

AB = np.dot(A, B)
BA = np.dot(B, A)

is_equal = np.array_equal(AB, BA)

# Print results
print("Matrix A:\n", A)
print("Matrix B:\n", B)
print("-" * 20)
print("AB:\n", AB)
print("BA:\n", BA)
print("-" * 20)
print(f"Does AB = BA? {is_equal}")