# Q34. Write a program to count the occurrences of a particular word in a text file.
word = input("Enter the word to count: ")
with open("Q02.py", "r") as f:
    content = f.read().lower()
words = content.split()
count = 0
for w in words:
    if w.strip(".,!?;:") == word.lower():
        count += 1
print("Occurrences of", word, ":", count)
