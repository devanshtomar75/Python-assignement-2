# Q023: Write a program to find the greatest among two numbers.
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
if a > b:
    print(f"{a} is greater.")
elif b > a:
    print(f"{b} is greater.")
else:
    print("Both numbers are equal.")
