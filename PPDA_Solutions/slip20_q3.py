# Slip 20 - Question 3: Display a CSV file as a table
import csv
import os

filename = "students.csv"
if not os.path.exists(filename):
    with open(filename, "w", newline="") as f:
        csv.writer(f).writerows([["RollNo", "Name", "Marks"], [1, "Amit", 78],
                                 [2, "Neha", 91], [3, "Ravi", 65]])

with open(filename, newline="") as f:
    rows = list(csv.reader(f))

widths = [max(len(r[i]) for r in rows) for i in range(len(rows[0]))]
line = "+" + "+".join("-" * (w + 2) for w in widths) + "+"
print(line)
for i, row in enumerate(rows):
    print("| " + " | ".join(v.ljust(w) for v, w in zip(row, widths)) + " |")
    if i == 0:
        print(line)
print(line)
