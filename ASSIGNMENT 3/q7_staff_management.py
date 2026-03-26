#docstring Question7
"""Program to store and display staff details using file handling."""

print(__doc__)
print()

class Staff:
    def __init__(self):
        self.emp_id = ""
        self.full_name = ""
        self.address = ""
        self.phone_number = ""
        self.marital_status = ""
        self.dependents = ""
        self.salary = ""

def add_staff():
    staff = Staff()
    staff.emp_id = input("Enter Employee ID: ")
    staff.full_name = input("Enter Full Name: ")
    staff.address = input("Enter Address: ")
    staff.phone_number = input("Enter Phone Number: ")
    staff.marital_status = input("Enter Marital Status: ")
    staff.dependents = input("Enter Number of Dependents: ")
    staff.salary = input("Enter Salary: ")
    return staff

def save_staff(staff_list):
    try:
        file = open("staff.csv", "a")
        for s in staff_list:
            file.write(s.emp_id + "," + s.full_name + "," + s.address + "," +
                       s.phone_number + "," + s.marital_status + "," + s.dependents + "," + s.salary + "\n")
        file.close()
        print("Staff data saved successfully.")
    except:
        print("Error: Could not save staff data.")

def view_staff():
    try:
        file = open("staff.csv", "r")
        print("\nStaff List:")
        for line in file:
            fields = line.strip().split(",")
            print("Employee ID:", fields[0])
            print("Full Name:", fields[1])
            print("Address:", fields[2])
            print("Phone Number:", fields[3])
            print("Marital Status:", fields[4])
            print("Dependents:", fields[5])
            print("Salary:", fields[6])
            print("--------------------")
        file.close()
    except FileNotFoundError:
        print("Error: 'staff.csv' file not found.")

staff_members = []
n = int(input("How many staff members do you want to add? "))
for i in range(n):
    staff_members.append(add_staff())

save_staff(staff_members)

view_choice = input("Do you want to view staff list? (yes/no): ")
if view_choice.lower() == "yes":
    view_staff()