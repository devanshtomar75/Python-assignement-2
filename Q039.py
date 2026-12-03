# Q039: Write a program to check whether a number is prime using a loop.
num = int(input("Enter an integer: "))
if num <= 1:
    print(f"{num} is NOT a prime number.")
else:
    is_prime = True
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            is_prime = False
            break
    print(f"{num} is a Prime number." if is_prime else f"{num} is NOT a prime number.")
