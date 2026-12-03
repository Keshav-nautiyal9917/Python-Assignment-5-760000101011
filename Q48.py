# Q48. Write a program to demonstrate the use of os.path.exists() and os.path.getsize().
import os
filename = "Q02.py"
if os.path.exists(filename):
    print(filename, "exists")
    print("Size of file:", os.path.getsize(filename), "bytes")
else:
    print(filename, "does not exist")
