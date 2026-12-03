# Q028: Write a program to check whether a character is a vowel or consonant.
ch = input("Enter a single alphabet character: ").lower()
if len(ch) == 1 and ch.isalpha():
    if ch in "aeiou":
        print(f"'{ch}' is a Vowel.")
    else:
        print(f"'{ch}' is a Consonant.")
else:
    print("Invalid input. Please enter a single alphabet.")
