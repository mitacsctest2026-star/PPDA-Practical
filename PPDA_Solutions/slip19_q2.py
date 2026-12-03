# Slip 19 - Question 2: reduce with lambda: product and average
from functools import reduce

numbers = [2, 4, 6, 8, 10]
product = reduce(lambda a, b: a * b, numbers)
print("List:", numbers)
print("Product:", product)

total = reduce(lambda a, b: a + b, numbers)
print("Sum:", total, "Average:", total / len(numbers))
