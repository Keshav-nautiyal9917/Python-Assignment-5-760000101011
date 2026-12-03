# Q38. Write a program to read a text file and convert all lowercase letters into uppercase letters in another file.
# Warning: the source file is only read. The uppercase text is written to a different file.
# If that destination already exists, it is overwritten only after confirmation.
import os
source = input("Enter the source file path: ")
destination = input("Enter the destination file path: ")
if source == destination:
    print("Source and destination must be different so the original file is not changed")
else:
    proceed = True
    if os.path.exists(destination):
        confirm = input("Destination exists and will be overwritten. Continue? (yes/no): ")
        proceed = confirm.lower() == "yes"
    if not proceed:
        print("Operation cancelled")
    else:
        with open(source, "r") as src:
            content = src.read()
        with open(destination, "w") as dest:
            dest.write(content.upper())
        print("Converted content saved in", destination)
        with open(destination, "r") as f:
            print(f.read())
