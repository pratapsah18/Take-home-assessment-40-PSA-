#docstring Question3
"""Program to perform arithmetic operations and save results with date and time."""

print(__doc__)
print()

from datetime import datetime

while True:
    nums = input("Enter numbers separated by space: ").split()
    
    numbers = []
    for i in nums:
        numbers.append(int(i))

    add = 0
    for i in numbers:
        add = add + i

    sub = numbers[0]
    for i in numbers[1:]:
        sub = sub - i

    mul = 1
    for i in numbers:
        mul = mul * i

    div = numbers[0]
    for i in numbers[1:]:
        if i != 0:
            div = div / i

    now = datetime.now()

    file = open("results.txt", "a")
    file.write("Time: " + str(now) + "\n")
    file.write("Numbers: " + str(numbers) + "\n")
    file.write("Addition: " + str(add) + "\n")
    file.write("Subtraction: " + str(sub) + "\n")
    file.write("Multiplication: " + str(mul) + "\n")
    file.write("Division: " + str(div) + "\n\n")
    file.close()

    ch = input("Continue? (yes/no): ")
    if ch == "no":
        break

file = open("results.txt", "r")
print(file.read())
file.close()