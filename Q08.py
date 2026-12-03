# Q8. Write a program to count the total number of words in a text file.
with open("Assignment-5/Q02.py", "r") as f:
    content = f.read()
words = content.split()
print("Total words:", len(words))
