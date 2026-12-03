# Q15. Write a program to append additional text to an existing file.
# Warning: this program adds a line to the end of an existing file.
filename = input("Enter the file path: ")
confirm = input("Append a line to this file? (yes/no): ")
if confirm.lower() != "yes":
    print("Operation cancelled")
else:
    with open(filename, "a") as f:
        f.write("This line is appended.\n")
    with open(filename, "r") as f:
        print(f.read())
