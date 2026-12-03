# Q16. Write a program to demonstrate the difference between write mode and append mode.
with open("demo.txt", "w") as f:
    f.write("First line\n")
with open("demo.txt", "w") as f:  # write mode
    f.write("Second line\n")
print("After write mode (old content erased):")
with open("demo.txt", "r") as f:
    print(f.read())

with open("demo.txt", "a") as f:  # append mode 
    f.write("Third line\n")
print("After append mode (old content kept):")
with open("demo.txt", "r") as f:
    print(f.read())
