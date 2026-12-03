# Q28. Write a program to change the file pointer position using seek().
with open("sample.txt", "w") as f:
    f.write("Python is easy to learn.\n")

with open("sample.txt", "r") as f:
    f.seek(7)
    print("After seek(7), read 4 characters:", f.read(4))
    f.seek(0)
    print("After seek(0), read 6 characters:", f.read(6))
