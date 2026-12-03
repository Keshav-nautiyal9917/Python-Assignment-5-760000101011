# Q10. Write a program to display the contents of a file in reverse order of lines.
with open("Assignment-5/Q02.py", "r") as f:
    lines = f.readlines()
for line in reversed(lines):
    print(line.strip())
