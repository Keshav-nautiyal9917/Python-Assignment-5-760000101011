# Q27. Write a program to display the current file pointer position using tell().
with open("sample.txt", "w") as f:
    f.write("Python is easy to learn.\nPython is powerful.\n")

with open("sample.txt", "r") as f:
    print("Position at start:", f.tell())
    f.read(6)
    print("Position after reading 6 characters:", f.tell())
    f.readline()
    print("Position after reading rest of the line:", f.tell())
