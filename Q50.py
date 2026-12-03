# Q50. Write a program to create a text file, write data into it, read its contents, close it and finally delete it.
import os
f = open("temp_demo.txt", "w")
f.write("Temporary file data.")
f.close()

f = open("temp_demo.txt", "r")
print("File content:", f.read())
f.close()

os.remove("temp_demo.txt")
print("File deleted. Exists?", os.path.exists("temp_demo.txt"))
