# Q32. Write a program to count the number of uppercase and lowercase letters in a file.
with open("Q02.py", "r") as f:
    content = f.read()
upper = 0
lower = 0
for ch in content:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
print("Uppercase letters:", upper)
print("Lowercase letters:", lower)
