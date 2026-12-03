# Q39. Write a program to read a file and write its contents into another file in reverse character order.
# Warning: the source file is only read. Reversed text is written to a different file.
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
            dest.write(content[::-1])
        with open(destination, "r") as f:
            print("Reversed content:", f.read())
