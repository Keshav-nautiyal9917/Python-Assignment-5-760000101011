# Q33. Write a program to count the number of digits and special characters in a text file.
with open("Q02.py", "r") as f:
    content = f.read()
digits = 0
special = 0
for ch in content:
    if ch.isdigit():
        digits += 1
    elif not ch.isalnum() and not ch.isspace():
        special += 1
print("Digits:", digits)
print("Special characters:", special)
