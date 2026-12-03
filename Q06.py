# Q6. Write a program to count the total number of characters in a text file.
with open("Assignment-5/Q02.py", "r") as f:
    content = f.read()
print("Total characters:", len(content))
