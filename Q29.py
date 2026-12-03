# Q29. Write a program to read a file from a specified file pointer position.
with open("Q02.py", "r") as f:
    f.seek(10)
    print("Content from position 10:")
    print(f.read())
