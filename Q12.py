# Q12. Write a program to write five student names into a text file.
students = ["Aarohi", "Ayush", "Divya", "Nitin", "Keshav Nautiyal"]
with open("students.txt", "w") as f:
    for name in students:
        f.write(name + "\n")
print("Five student names written to students.txt")
