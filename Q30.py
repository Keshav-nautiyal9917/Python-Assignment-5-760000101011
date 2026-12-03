# Q30. Write a program to demonstrate the use of close() and check whether a file is closed.
f = open("sample.txt", "w")
f.write("Testing close() function")
print("Is file closed?", f.closed)
f.close()
print("Is file closed after close()?", f.closed)
