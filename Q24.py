# Q24. Write a program to demonstrate opening a file in read and write mode (r+).
# Warning: this program writes extra text into the chosen file using r+ mode.
filename = input("Enter the file path: ")
confirm = input("Add text to this file using r+ mode? (yes/no): ")
if confirm.lower() != "yes":
    print("Operation cancelled")
else:
    f = open(filename, "r+")
    print("Read:", f.read())
    f.write(" Added using r+.")
    f.seek(0)
    print("After write:", f.read())
    f.close()
