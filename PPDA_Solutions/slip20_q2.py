# Slip 20 - Question 2: Diagonal matrix, matrix multiplication, dot product
import numpy as np

print("Diagonal matrix:\n", np.diag([5, 10, 15]))
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])
print("Matrix multiplication:\n", A @ B)
x = np.array([1, 2, 3])
y = np.array([4, 5, 6])
print("Dot product:", np.dot(x, y))
