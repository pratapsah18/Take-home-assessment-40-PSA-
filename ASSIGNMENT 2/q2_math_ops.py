#docstring Question2
"""Program to implement separate functions for addition, multiplication, division, floor division, and exponentiation using two inputs."""

print(__doc__)
print()




def addition(a, b):
    return a + b

def multiplication(a, b):
    return a * b

def division(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b

def floor_division(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a // b

def exponentiation(a, b):
    return a ** b


num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

print("\n--- Results ---")
print("Addition:", addition(num1, num2))
print("Multiplication:", multiplication(num1, num2))
print("Division:", division(num1, num2))
print("Floor Division:", floor_division(num1, num2))
print("Exponentiation:", exponentiation(num1, num2))