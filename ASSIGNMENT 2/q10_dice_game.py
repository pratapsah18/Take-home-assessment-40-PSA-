#docstring Question10
"""Program to create a dice guessing game that compares user input with a random value and displays appropriate results."""

print(__doc__)
print()


import random

dice = random.randint(1, 6)
guess = int(input("Guess the dice value (1-6): "))

if guess == dice:
    print("😊 Correct! The dice was", dice)
elif abs(guess - dice) == 1:
    print("😐 Close! The dice was", dice)
else:
    print("😞 Wrong! The dice was", dice)