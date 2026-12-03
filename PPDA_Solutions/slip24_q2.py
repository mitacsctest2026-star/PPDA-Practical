# Slip 24 - Question 2: Symmetric difference, membership, disjoint, removal
a, b = {1, 2, 3, 4}, {3, 4, 5}
print("a. Symmetric difference:", a ^ b)
value = int(input("Enter a value to search in set A: "))
print("b. Present?", value in a)
print("c. No common elements?", a.isdisjoint(b))
a -= b
print("d. First set after removing intersection:", a)
