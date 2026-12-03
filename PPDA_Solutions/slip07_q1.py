# Slip 7 - Question 1: Prime number
n = int(input("Enter a number: "))
is_prime = n > 1 and all(n % i != 0 for i in range(2, int(n ** 0.5) + 1))
print(n, "is" if is_prime else "is not", "a Prime number")
