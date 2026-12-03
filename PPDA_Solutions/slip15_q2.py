# Slip 15 - Question 2: Handling UnicodeDecodeError
# create a file with a byte that is not valid UTF-8
with open("bad_encoding.txt", "wb") as f:
    f.write("Café".encode("latin-1"))

try:
    with open("bad_encoding.txt", encoding="utf-8") as f:
        print(f.read())
except UnicodeDecodeError as e:
    print("Encoding error handled:", e)
    with open("bad_encoding.txt", encoding="latin-1") as f:
        print("Read using latin-1:", f.read())
