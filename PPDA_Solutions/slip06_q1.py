# Slip 6 - Question 1: Perfect number
n = int(input("Enter a number: "))
total = sum(i for i in range(1, n) if n % i == 0)
print(n, "is" if n > 0 and total == n else "is not", "a Perfect number")
