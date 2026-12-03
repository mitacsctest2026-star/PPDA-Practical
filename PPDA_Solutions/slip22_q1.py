# Slip 22 - Question 1: Count words, lines and characters
import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w") as f:
        f.write("Python is easy to learn.\nData analytics uses Python.\n")

with open(filename, encoding="utf-8") as f:
    text = f.read()
print("Contents:\n" + text)
print("Lines:", len(text.splitlines()))
print("Words:", len(text.split()))
print("Characters (including spaces and newlines):", len(text))
