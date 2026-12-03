# Slip 18 - Question 1: Email validation using regex
import re

pattern = r"[A-Za-z0-9]+(?:[._%+-][A-Za-z0-9]+)*@(?:[A-Za-z0-9-]+\.)+[A-Za-z]{2,}"
text = """Contact user@example.com or admin.team@college.edu.in.
Invalid ones: abc@, @xyz.com, name@domain"""

print("Valid emails found:", re.findall(r"(?<![\w.@+-])" + pattern + r"(?![\w@-])", text))

for e in ["user@example.com", "wrong@@mail.com"]:
    print(e, "->", "Valid" if re.fullmatch(pattern, e) else "Invalid")
