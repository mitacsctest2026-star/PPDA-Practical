# Slip 21 - Question 1: Dictionary: squares, sort, max/min, sum, product
import math

n = int(input("Enter n: "))
d = {x: x * x for x in range(1, n + 1)}
print("1. Dictionary:", d)

unsorted = {3: 30, 1: 10, 2: 20}
print("2. Sorted by key:", dict(sorted(unsorted.items())))
print("3. Max value:", max(d.values()), "Min value:", min(d.values()))
print("4. Sum of values:", sum(d.values()))
print("5. Product of values:", math.prod(d.values()))
