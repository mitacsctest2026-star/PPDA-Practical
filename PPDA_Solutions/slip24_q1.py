# Slip 24 - Question 1: Alphabet pattern
rows = int(input("Enter number of rows (1-26): "))
for i in range(1, rows + 1):
    print(*[chr(65 + j) for j in range(i)])
