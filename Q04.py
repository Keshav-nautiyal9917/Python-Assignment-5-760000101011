# Q4. Write a program to read a file line by line using the readline() function.
with open("Assignment-5/Q02.py", "r") as f:
    line = f.readline()
    while line:
        print(line.strip())
        line = f.readline()
