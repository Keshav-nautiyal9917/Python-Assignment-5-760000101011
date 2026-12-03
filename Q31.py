# Q31. Write a program to count the number of vowels in a text file.
with open("Q02.py", "r") as f:
    content = f.read()
vowels = 0
for ch in content.lower():
    if ch in "aeiou":
        vowels += 1
print("Number of vowels in file:", vowels)
