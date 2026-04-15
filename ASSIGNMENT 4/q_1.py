"""
Program to create a NumPy array and perform basic operations
like sum, average, maximum and minimum values.
"""

import numpy as np


numbers = np.array([10, 20, 30, 40, 50])

sum_value = numbers.sum()
avg_value = numbers.mean()

max_value = numbers.max()
min_value = numbers.min()

print("Array elements:", numbers)
print("Sum of elements:", sum_value)
print("Average value:", avg_value)
print("Maximum value:", max_value)
print("Minimum value:", min_value)

