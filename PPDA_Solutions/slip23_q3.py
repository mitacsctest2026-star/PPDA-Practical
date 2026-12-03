# Slip 23 - Question 3: Element-wise array operations
import numpy as np

a = np.random.randint(1, 20, size=5)
b = np.random.randint(1, 20, size=5)      # starts at 1, so no division by zero
print("A:", a)
print("B:", b)
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", np.round(a / b, 2))
