# Slip 15 - Question 1: Random array: sort and index of maximum
import numpy as np

a = np.random.randint(1, 100, size=10)
print("Original:", a)
s = np.sort(a)
print("Sorted:", s)
print("Maximum:", s.max(), "at index", np.argmax(s))
