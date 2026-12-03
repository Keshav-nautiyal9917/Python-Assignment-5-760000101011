# Q36. Write a program to find the longest word in a text file.
with open("Q02.py", "r") as f:
    words = f.read().split()
longest = ""
for w in words:
    w = w.strip(".,!?;:")
    if len(w) > len(longest):
        longest = w
print("Longest word:", longest)
