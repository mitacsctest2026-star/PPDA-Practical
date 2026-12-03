# Slip 16 - Question 1: Set difference, subset, intersection, union
a, b, c = {1, 2, 3, 4}, {3, 4, 5, 6}, {4, 6, 7}
print("1. a - b:", a - b)
print("2. Is {1, 2} a subset of a?", {1, 2}.issubset(a))
print("3. Intersection:", a & b & c)
print("4. Union:", a | b | c)
