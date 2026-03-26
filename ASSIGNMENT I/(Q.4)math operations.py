#docstring Question4
"""Program to calculate cube, cube root, logarithms, and power of a given number."""

print(__doc__)
print()

import math

n = float(input("Enter a number: "))

print("Cube:", n ** 3)
print("Cube Root:", n ** (1/3))
print("Natural Log:", math.log(n))
print("Log base 2:", math.log2(n))
print("Power 6:", n ** 6)

