# Q003: Write a program to calculate the remainder without using the modulus operator.
dividend = int(input("Enter dividend: "))
divisor = int(input("Enter divisor: "))

quotient = dividend // divisor
remainder = dividend - (quotient * divisor)
print("Remainder:", remainder)
