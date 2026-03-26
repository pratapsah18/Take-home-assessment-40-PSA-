#docstring Question7
"""Program to find numbers divisible by 9 but not by 6 within a given range."""

print(__doc__)
print()

start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

for i in range(start, end + 1):
    if i % 9 == 0 and i % 6 != 0:
        print(i)

        