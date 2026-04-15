"""
Program to create a NumPy array with random numbers,
then sort the array and convert it into a matrix form.
"""

import numpy as np


arr = np.random.randint(1, 20, 12)

print("Original Array:", arr)


sorted_arr = np.sort(arr)

print("Sorted Array:", sorted_arr)


matrix = sorted_arr.reshape(3, 4)

print("\nReshaped Matrix:")
print(matrix)