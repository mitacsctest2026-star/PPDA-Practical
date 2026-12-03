# Slip 27 - Question 1: Number types, square root, area and perimeter
import math

i, f, c = 10, 3.14, 2 + 3j
for v in (i, f, c):
    print(v, type(v))

n = float(input("Enter a number for square root: "))
print("Square root:", math.sqrt(n) if n >= 0 else "not real for negative numbers")

length = float(input("Rectangle length: "))
width = float(input("Rectangle width: "))
print("Rectangle area:", length * width)

side = float(input("Square side: "))
print("Square area:", side ** 2, "Perimeter:", 4 * side)
