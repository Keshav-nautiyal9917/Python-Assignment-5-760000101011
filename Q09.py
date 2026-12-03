# Q9. Write a program to display only those lines of a file that contain a particular word.
word = input("Enter the word to search: ")
found = False
with open("Assignment-5/Q02.py", "r") as f:
    for line in f:
        if word in line:
            print(line.strip())
            found = True
if not found:
    print("No line contains the word", word)
