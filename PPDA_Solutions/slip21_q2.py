# Slip 21 - Question 2: 3x3 random array: mean, median, std
import numpy as np

a = np.random.randint(1, 100, size=(3, 3))
print("Array:\n", a)
print("Mean:", np.mean(a))
print("Median:", np.median(a))
print("Standard deviation:", np.std(a))
