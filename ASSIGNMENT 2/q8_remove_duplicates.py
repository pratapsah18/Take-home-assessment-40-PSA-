#docstring Question8
"""Program to remove duplicate numbers from a list and display them in ascending order."""

print(__doc__)
print()



numbers = input("Enter numbers separated by space: ").split()
numbers = [int(num) for num in numbers]

new_list = []
for num in numbers:
    if num not in new_list:
        new_list.append(num)

new_list.sort()
print(new_list)

