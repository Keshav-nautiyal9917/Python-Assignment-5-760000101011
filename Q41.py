# Q41. Write a program to check whether a specified file exists using standard file-related functions.
import os
filename = "Q02.py"
if os.path.exists(filename):
    print(filename, "exists")
else:
    print(filename, "does not exist")
print("missing.txt exists?", os.path.exists("missing.txt"))
print("Is Q02.py a file?", os.path.isfile(filename))
