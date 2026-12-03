# Slip 9 - Question 1: Lists and dictionaries
keys, values = ["a", "b", "c"], [1, 2, 3]
print("1. Two lists to dict:", dict(zip(keys, values)))
print("2. Tuples to dict:", dict([("x", 10), ("y", 20)]))
original = [1, 2, 3]
clone = original.copy()
print("3. Cloned list:", clone)
words = ["data", "python", "is", "analytics"]
n = int(input("Enter n: "))
print("4. Words longer than n:", [w for w in words if len(w) > n])
d = {"a": 10, "b": 20, "c": 10, "d": 30}
unique = {}
for k, v in d.items():
    if v not in unique.values():
        unique[k] = v
print("5. Duplicate values removed:", unique)
