# Slip 4 - Question 1: Factorial of a non-negative integer
def factorial(n):
    if n < 0:
        raise ValueError("Number must be non-negative")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

n = int(input("Enter a non-negative integer: "))
try:
    print("Factorial of", n, "is", factorial(n))
except ValueError as e:
    print(e)
