# Q037: Write a program to count the number of digits in a given integer.
num = int(input("Enter an integer: "))
n = abs(num)
count = 1 if n == 0 else 0
while n > 0:
    n //= 10
    count += 1
print("Number of digits:", count)
