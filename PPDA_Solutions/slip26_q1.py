# Slip 26 - Question 1: Even numbers sum and best two of three tests
evens = list(range(2, 21, 2))
print("Even numbers:", evens)
print("Sum:", sum(evens))

marks = [float(input(f"Enter marks of test {i}: ")) for i in range(1, 4)]
best_two = sorted(marks, reverse=True)[:2]
print("Best two:", best_two)
print("Average of best two:", sum(best_two) / 2)
