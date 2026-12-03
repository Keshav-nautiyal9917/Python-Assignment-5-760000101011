# Q40. Write a program to merge the contents of two text files into a third file.
# Warning: the two source files are only read. Their contents are written into a third file.
# If that third file already exists, it is overwritten only after confirmation.
import os
file1 = input("Enter the first source file path: ")
file2 = input("Enter the second source file path: ")
merged = input("Enter the merged file path: ")
if merged == file1 or merged == file2:
    print("The merged file must be different from both source files")
else:
    proceed = True
    if os.path.exists(merged):
        confirm = input("Merged file exists and will be overwritten. Continue? (yes/no): ")
        proceed = confirm.lower() == "yes"
    if not proceed:
        print("Operation cancelled")
    else:
        with open(file1, "r") as f1:
            data1 = f1.read()
        with open(file2, "r") as f2:
            data2 = f2.read()
        with open(merged, "w") as f3:
            f3.write(data1)
            f3.write(data2)
        with open(merged, "r") as f:
            print("Merged content:")
            print(f.read())
