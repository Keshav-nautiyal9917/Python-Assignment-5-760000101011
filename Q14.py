# Q14. Write a program to accept text from the user and store it in a file.
text = input("Enter some text: ")
with open("user_text.txt", "w") as f:
    f.write(text)
print("Text saved in user_text.txt")
