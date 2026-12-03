# Q46. Write a program to display all filenames present in a specified directory.
import os
directory = "." 
print("Files in", directory, ":")
for name in os.listdir(directory):
    print(name)
