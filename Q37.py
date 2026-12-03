# Q37. Write a program to read a file and display only those lines that start with a particular character.
ch = input("Enter the starting character: ")
found = False
with open("Q02.py", "r") as f:
    for line in f:
        if line.startswith(ch):
            print(line.strip())
            found = True
if not found:
    print("No line starts with", ch)
