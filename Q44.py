# Q44. Write a program to delete an existing file using the os module.
# Warning: this program permanently deletes the chosen file.
import os
filename = input("Enter the file path to delete: ")
print("Before delete, exists?", os.path.exists(filename))
confirm = input("Delete this file permanently? (yes/no): ")
if confirm.lower() != "yes":
    print("Operation cancelled")
elif os.path.exists(filename):
    os.remove(filename)
    print("After delete, exists?", os.path.exists(filename))
else:
    print(filename, "does not exist")
