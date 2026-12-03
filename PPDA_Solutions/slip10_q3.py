# Slip 10 - Question 3: Handling FileNotFoundError
name = input("Enter file name: ")
try:
    with open(name) as f:
        print(f.read())
except FileNotFoundError:
    print("Error: the file", repr(name), "does not exist")
