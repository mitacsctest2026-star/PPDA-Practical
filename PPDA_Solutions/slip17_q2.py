# Slip 17 - Question 2: Handling AttributeError
numbers = [1, 2, 3]
try:
    numbers.append(4)
    print("After append:", numbers)
    numbers.push(5)          # lists have no push() method
except AttributeError as e:
    print("AttributeError handled:", e)
