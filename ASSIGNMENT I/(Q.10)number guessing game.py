#docstring Question10
"""Program to create a number guessing game with limited attempts and hints."""

print(__doc__)
print()



import random

number = random.randint(1, 50)
attempts = 7

for i in range(attempts):
    guess = int(input("Guess the number: "))
    
    if guess > number:
        print("Too high")
    elif guess < number:
        print("Too low")
    else:
        print(f"Correct! The number was {number}.")
        break
else:
    print(f"Better luck next time! The number was {number}.")