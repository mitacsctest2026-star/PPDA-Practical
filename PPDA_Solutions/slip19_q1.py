# Slip 19 - Question 1: Palindrome number
n = input("Enter a number: ").strip()
print(n, "is" if n == n[::-1] else "is not", "a Palindrome")
