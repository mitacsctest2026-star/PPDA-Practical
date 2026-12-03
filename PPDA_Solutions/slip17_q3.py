# Slip 17 - Question 3: map, reduce and sorted with lambda
from functools import reduce

nums = [1, 2, 3, 4, 5]
squares = list(map(lambda x: x ** 2, nums))
print("Squares:", squares)
print("Sum of squares:", reduce(lambda a, b: a + b, squares))

pairs = [("Amit", 82), ("Neha", 95), ("Ravi", 67)]
print("Sorted by second element:", sorted(pairs, key=lambda t: t[1]))
