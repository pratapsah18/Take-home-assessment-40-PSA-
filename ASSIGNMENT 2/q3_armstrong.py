#docstring Question3
"""Program to check whether a given string represents an Armstrong number and display the result."""

print(__doc__)
print()


def armstrong_check(num_str):
    num = int(num_str)
    length = len(num_str)
    total = 0

    for i in num_str:
        total = total + int(i) ** length

    if total == num:
        print("Armstrong Number")
    else:
        print("Not an Armstrong Number")


number = input("Enter a number: ")
armstrong_check(number)