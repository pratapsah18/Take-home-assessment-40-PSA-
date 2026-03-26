#docstring Question3
"""Program to check whether a number is positive, even, positive odd, negative, or negative odd."""

print(__doc__)
print()


num = int(input("Enter a number: "))

if num > 0:
    if num % 2 == 0:
        print("Positive Even")
    else:
        print("Positive Odd")
elif num < 0:
    if num % 2 == 0:
        print("Negative even")
    else:
        print("Negative Odd")
else:
    print("Number is Zero")


