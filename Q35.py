# Q35. Write a program to search for a specific word in a file and display whether it exists.
word = input("Enter the word to search: ")
with open("Q02.py", "r") as f:
    content = f.read()
if word in content:
    print(word, "exists in the file")
else:
    print(word, "does not exist in the file")
