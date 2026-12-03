# Slip 16 - Question 2: filter with lambda
nums = [5, -3, 0, 8, -1, 12]
print("Non-negative:", list(filter(lambda x: x >= 0, nums)))

names = ["Amit", "Priyanka", "Ravi", "Siddharth", "Neha"]
print("Longer than 5 characters:", list(filter(lambda n: len(n) > 5, names)))
