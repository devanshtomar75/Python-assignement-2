# Q017: Write a program to check whether a number is even or odd using a bitwise operator.
num = int(input("Enter an integer: "))
if num & 1:
    print(f"{num} is Odd.")
else:
    print(f"{num} is Even.")
