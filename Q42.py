# Q42. Write a program to display the name and other available information of a file using appropriate file-related functions.
import os
import time
filename = "Q02.py"
print("File name:", os.path.basename(filename))
print("Absolute path:", os.path.abspath(filename))
print("Size (bytes):", os.path.getsize(filename))
print("Last modified:", time.ctime(os.path.getmtime(filename)))
