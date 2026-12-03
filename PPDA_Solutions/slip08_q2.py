# Slip 8 - Question 2: map with lambda: temperature and string length
celsius = [0, 25, 37, 100]
print("Fahrenheit:", list(map(lambda c: c * 9 / 5 + 32, celsius)))

words = ["python", "data", "analytics"]
print("Lengths:", list(map(lambda s: len(s), words)))
