"""
This program accepts a list of numbers from the user,
sorts the list, and performs slicing on different index ranges.
"""


numbers = []

print("Enter at least 12 numbers:")

for i in range(12):
    num = int(input(f"Input number {i+1}: "))
    numbers.append(num)


numbers.sort()

print("\nSorted List (Ascending):", numbers)


slice1 = numbers[3:6]
slice2 = numbers[6:9]
slice3 = numbers[4:10]

print("Elements from index 3 to 6:", slice1)
print("Elements from index 6 to 9:", slice2)
print("Elements from index 4 to 10:", slice3)


desc_numbers = sorted(numbers, reverse=True)

print("\nSorted List (Descending):", desc_numbers)


print("Elements from index 3 to 6:", desc_numbers[3:6])
print("Elements from index 6 to 9:", desc_numbers[6:9])
print("Elements from index 4 to 10:", desc_numbers[4:10])