# Q11. Write a program to create a new text file and write a welcome message into it.
with open("welcome.txt", "w") as f:
    f.write("Welcome to Python File Handling!")
print("File created and message written successfully")
