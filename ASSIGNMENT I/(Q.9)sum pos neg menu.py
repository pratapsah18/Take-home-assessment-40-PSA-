#docstring Question9
"""Program to calculate separate sums of positive and negative numbers using a menu-driven approach."""

print(__doc__)
print()



pos_sum = 0
neg_sum = 0

while True:
    print("Menu")
    print("1. Enter a number")
    print("2. Show sums")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        num = float(input("Enter a number: "))
        
        if num > 0:
            pos_sum += num
        elif num < 0:
            neg_sum += num

    elif choice == "2":
        print("Sum of positive numbers:", pos_sum)
        print("Sum of negative numbers:", neg_sum)

    elif choice == "3":
        print("Exiting program...")
        break

    else:
        print("Invalid choice! Please try again.")
