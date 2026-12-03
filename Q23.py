# Q23. Write a program to demonstrate opening a file in append mode (a).
f = open("append_demo.txt", "a")  
f.write("This line is added in a mode.\n")
f.close()
print("Data appended in a mode")
with open("append_demo.txt", "r") as f:
    print(f.read())
