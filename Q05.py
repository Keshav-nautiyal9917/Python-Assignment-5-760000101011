# Q5. Write a program to read all lines of a file using the readlines() function.
with open("Assignment-5/Q02.py", "r") as f:
    lines = f.readlines()
print(lines)
for line in lines:
    print(line.strip())
