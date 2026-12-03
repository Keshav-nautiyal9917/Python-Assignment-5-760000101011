# Q43. Write a program to rename an existing file using the os module.
# Warning: this program renames a file. If the new name already exists, that file is replaced only after confirmation.
import os
old_name = input("Enter the existing file path: ")
new_name = input("Enter the new file path: ")
confirm = input("Rename this file? (yes/no): ")
if confirm.lower() != "yes":
    print("Operation cancelled")
elif not os.path.exists(old_name):
    print(old_name, "does not exist")
elif os.path.exists(new_name):
    replace = input("New name already exists and that file will be replaced. Continue? (yes/no): ")
    if replace.lower() != "yes":
        print("Operation cancelled")
    else:
        os.remove(new_name)
        os.rename(old_name, new_name)
        print("File renamed from", old_name, "to", new_name)
else:
    os.rename(old_name, new_name)
    print("File renamed from", old_name, "to", new_name)
