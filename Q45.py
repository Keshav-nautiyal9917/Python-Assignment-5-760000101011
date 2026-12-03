# Q45. Write a program to create a new directory using the os module.
import os
folder = "new_folder"
if not os.path.exists(folder):
    os.mkdir(folder)
    print("Directory", folder, "created")
else:
    print("Directory", folder, "already exists")
