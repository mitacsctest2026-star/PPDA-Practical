# Slip 5 - Question 1: Armstrong number
n = int(input("Enter a number: "))
digits = str(n)
total = sum(int(d) ** len(digits) for d in digits) if n >= 0 else None
print(n, "is" if total == n else "is not", "an Armstrong number")
