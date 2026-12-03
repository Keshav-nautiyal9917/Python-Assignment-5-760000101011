# Q13. Write a program to write multiple lines into a file using the writelines() function.
lines = ["Python is easy\n", "Python is powerful\n", "Python is popular\n"]
with open("lines.txt", "w") as f:
    f.writelines(lines)
print("Multiple lines written using writelines()")
