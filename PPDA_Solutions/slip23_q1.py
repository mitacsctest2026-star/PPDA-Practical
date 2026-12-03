# Slip 23 - Question 1: Number pattern
rows = int(input("Enter number of rows: "))
for i in range(1, rows + 1):
    print(*[i] * i)
