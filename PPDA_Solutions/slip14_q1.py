# Slip 14 - Question 1: Twin primes less than 1000
def is_prime(n):
    return n > 1 and all(n % i != 0 for i in range(2, int(n ** 0.5) + 1))

for p in range(3, 998, 2):
    if is_prime(p) and is_prime(p + 2):
        print((p, p + 2), end=" ")
print()
