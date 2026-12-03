# Q18. Write a program to write student details such as name, roll number and marks into a file.
name = "Keshav Nautiyal"
roll_no = 760000101011
marks = 85
with open("student_details.txt", "w") as f:
    f.write("Name: " + name + "\n")
    f.write("Roll Number: " + str(roll_no) + "\n")
    f.write("Marks: " + str(marks) + "\n")
print("Student details written to student_details.txt")
