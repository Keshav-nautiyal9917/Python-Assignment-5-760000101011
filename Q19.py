# Q19. Write a program to store the multiplication table of a given number in a text file.
n = int(input("Enter a number: "))
with open("table.txt", "w") as f:
    for i in range(1, 11):
        f.write(str(n) + " x " + str(i) + " = " + str(n * i) + "\n")
print("Multiplication table of", n, "saved in table.txt")
