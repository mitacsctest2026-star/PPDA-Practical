# Slip 10 - Question 2: Extract phone numbers using regex
import re

text = "Call (123) 456-7890 or 987-654-3210. Invalid: 12-3456-7890, 1234567890"
pattern = r"(?<![\w-])(?:\(\d{3}\) |\d{3}-)\d{3}-\d{4}(?![\w-])"
print("Phone numbers:", re.findall(pattern, text))
