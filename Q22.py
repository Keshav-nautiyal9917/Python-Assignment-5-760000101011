# Q22. Write a program to demonstrate opening a file in write mode (w).
f = open("write_demo.txt", "w")  
f.write("This is written in w mode.\n")
f.close()
print("Data written in w mode")
