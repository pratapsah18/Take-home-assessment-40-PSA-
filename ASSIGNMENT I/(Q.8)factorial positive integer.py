#docstring Question8
"""Program to calculate the factorial of a number with input validation."""

print(__doc__)
print()


num = input("Enter a positive integer: ")

if num.isdigit():
    num = int(num)
    fact = 1
    for i in range(1, num + 1):
        fact = fact * i
    print("Factorial:", fact)
else:
    print("Invalid input! Please enter a positive integer.")

    