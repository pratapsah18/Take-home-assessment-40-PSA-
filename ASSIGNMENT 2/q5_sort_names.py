#docstring Question5
"""Program to sort a list of student names in reverse alphabetical order using a function."""

print(__doc__)
print()



def reverse_sort_names(names):
    names.sort()
    names.reverse()
    return names

students = []
n = int(input("How many students? "))
for i in range(n):
    name = input(f"Enter name {i+1}: ")
    students.append(name)

print(reverse_sort_names(students))