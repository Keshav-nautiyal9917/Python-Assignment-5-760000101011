# Q25. Write a program to demonstrate opening a file in write and read mode (w+).
f = open("wplus.txt", "w+")  
f.write("Written using w+ mode.")
f.seek(0)
print("Read:", f.read())
f.close()
