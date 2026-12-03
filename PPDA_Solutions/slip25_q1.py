# Slip 25 - Question 1: 3D random array and flatten
import numpy as np

a = np.random.rand(2, 3, 4)
print("3D array:\n", a)
flat = a.flatten()
print("Flattened:", flat)
print("Shape:", a.shape, "->", flat.shape)
