# Q7. Write a program to count the total number of lines in a text file.
with open("Assignment-5/Q02.py", "r") as f:
    lines = f.readlines()
print("Total lines:", len(lines))
