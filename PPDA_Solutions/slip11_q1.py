# Slip 11 - Question 1: Lambda: add two numbers, even or odd
add = lambda a, b: a + b
even_odd = lambda n: "Even" if n % 2 == 0 else "Odd"

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print("Sum:", add(a, b))
print(a, "is", even_odd(a))
