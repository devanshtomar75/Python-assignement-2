# Q038: Write a program to calculate the sum of digits of a given number.
num = abs(int(input("Enter an integer: ")))
total = 0
while num > 0:
    total += num % 10
    num //= 10
print("Sum of digits:", total)
