#docstring Question1
"""Program to create a function that takes two integers and displays their sum, difference, product, and quotient."""

print(__doc__)
print()


def calculate(num1, num2):
    sum_result = num1 + num2
    difference_result = num1 - num2
    product_result = num1 * num2

    if num2 == 0:
        quotient_result = "undefined (cannot divide by zero)"
    else:
        quotient_result = num1 / num2

    print("\n--- Results ---")
    print("Sum        :", sum_result)
    print("Difference :", difference_result)
    print("Product    :", product_result)
    print("Quotient   :", quotient_result)


num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

calculate(num1, num2)

