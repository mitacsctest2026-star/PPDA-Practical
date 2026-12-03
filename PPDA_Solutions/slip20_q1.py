# Slip 20 - Question 1: Dictionary: add, merge, iterate, check, remove
d = {"a": 1, "b": 2}
d["c"] = 3
print("1. After adding key:", d)
merged = {**d, **{"x": 10, "y": 20}}
print("2. Merged:", merged)
print("3. Iteration:")
for key, value in merged.items():
    print("  ", key, "->", value)
key = input("Enter key to check: ")
print("4. Exists?", key in merged)
merged.pop("a", None)
print("5. After removing 'a':", merged)
