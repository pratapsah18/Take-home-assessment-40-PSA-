"""
Program to take two matrices from the user and perform
addition, subtraction, and multiplication using NumPy.
It also checks whether operations are possible or not.
"""

import numpy as np


def get_matrix(name):
    print(f"\nEnter details for Matrix {name}")
    rows = int(input("Rows: "))
    cols = int(input("Columns: "))

    print(f"Enter {rows * cols} values:")

    values = []
    for i in range(rows * cols):
        values.append(int(input(f"Value {i+1}: ")))

    matrix = np.array(values).reshape(rows, cols)
    return matrix, rows, cols



A, r1, c1 = get_matrix("A")
B, r2, c2 = get_matrix("B")


print("\nMatrix A:\n", A)
print("\nMatrix B:\n", B)


if r1 == r2 and c1 == c2:
    print("\nAddition:\n", A + B)
    print("\nSubtraction:\n", A - B)
else:
    print("\nAddition/Subtraction not possible (dimension mismatch)")


if c1 == r2:
    print("\nMultiplication:\n", np.matmul(A, B))
else:
    print("\nMultiplication not possible")