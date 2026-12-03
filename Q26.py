# Q26. Write a program to demonstrate opening a file in append and read mode (a+).
# Warning: this program appends a new line to the chosen file using a+ mode.
filename = input("Enter the file path: ")
confirm = input("Append a line using a+ mode? (yes/no): ")
if confirm.lower() != "yes":
    print("Operation cancelled")
else:
    f = open(filename, "a+")
    f.write("New line added using a+.\n")
    f.seek(0)
    print(f.read())
    f.close()
