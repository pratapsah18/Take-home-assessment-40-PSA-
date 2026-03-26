#docstring Question
"""Program to take student input and append records to 'records.csv'."""

print(__doc__)
print()

name = input("Enter student name: ")
roll = input("Enter roll number: ")
program = input("Enter program: ")
year = input("Enter year: ")
group = input("Enter group: ")

file = open("records.csv", "a")
file.write("\n" + name + "," + roll + "," + program + "," + year + "," + group)
file.close()

print("Record added successfully.")
