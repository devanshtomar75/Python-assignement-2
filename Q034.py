# Q034: Write a program to calculate the factorial of a given number using a loop.
n = int(input("Enter a non-negative integer: "))
fact = 1
for i in range(1, n + 1):
    fact *= i
print(f"Factorial of {n} is {fact}")
