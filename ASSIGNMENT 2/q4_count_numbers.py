#docstring Question4
"""Program to count how many times each number appears in a list and store the result in a dictionary."""

print(__doc__)
print()




def count_numbers(lst):
    result = {}
    for num in lst:
        if num in result:
            result[num] += 1
        else:
            result[num] = 1
    return result

list1 = [1, 2, 2, 3, 3, 3]
list2 = [4, 4, 5, 6, 6, 6, 6]
list3 = [7, 8, 7, 8, 7, 9]

print(count_numbers(list1))
print(count_numbers(list2))
print(count_numbers(list3))