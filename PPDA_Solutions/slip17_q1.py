# Slip 17 - Question 1: Keyword search and word frequency
import os
import re
from collections import Counter

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w") as f:
        f.write("Python is easy to learn.\nData analytics uses Python.\nPractice makes perfect.\n")

keyword = input("Enter keyword: ").strip().lower()
with open(filename, encoding="utf-8") as f:
    lines = f.readlines()

print("Matching lines:")
found = False
for number, line in enumerate(lines, 1):
    if keyword in line.lower():
        print(number, ":", line.strip())
        found = True
if not found:
    print("No match")

freq = Counter(re.findall(r"\w+", " ".join(lines).lower()))
print("\nWord frequency:")
for word, count in freq.most_common():
    print(word, ":", count)
