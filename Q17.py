# Q17. Write a program to copy the contents of one text file into another file.
# Warning: the source file is only read. If the destination exists, it is overwritten after confirmation.
import os
source = input("Enter the source file path: ")
destination = input("Enter the destination file path: ")
if source == destination:
    print("Source and destination must be different files")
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
            dest.write(content)
        print("Content copied from", source, "to", destination)
        with open(destination, "r") as f:
            print(f.read())
