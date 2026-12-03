# Slip 22 - Question 2: Replace multiple spaces with one
import re

s = "Python    is   a     great      language"
print("Original:", s)
print("Modified:", re.sub(r" {2,}", " ", s))
