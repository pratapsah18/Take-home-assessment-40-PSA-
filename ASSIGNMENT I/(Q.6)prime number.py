#docstring Question6
"""Program to display all prime numbers in a given range and calculate their count and sum."""

print(__doc__)
print()


start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

count = 0
total = 0

for num in range(start, end + 1):
    if num > 1:
        prime = True
        for i in range(2, num):
            if num % i == 0:
                prime = False
                break
        if prime:
            print(num)
            count += 1
            total += num

print("Count:", count)
print("Sum:", total)

