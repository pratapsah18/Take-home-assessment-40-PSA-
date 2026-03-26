#docstring Question1
"""Program to read 'records.csv' and display student details."""

print(__doc__)
print()


try:
    file = open("records.csv", "r")
    print("student_name, roll_no, program, year, group")
    for line in file:
        print(line.strip())
    file.close()
except FileNotFoundError:
    print("Error: 'records.csv' file not found.")