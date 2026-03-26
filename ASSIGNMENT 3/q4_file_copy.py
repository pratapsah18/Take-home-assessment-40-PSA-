#docstring Question4
"""Program to copy content from one file to another using exception handling."""

print(__doc__)
print()


try:
    input_file = input("Enter input file name: ")
    output_file = input("Enter output file name: ")

    file1 = open(input_file, "r")

    try:
        file2 = open(output_file, "x")
    except FileExistsError:
        print("Error: Output file already exists.")
        file1.close()
    else:
        for line in file1:
            file2.write(line)
        file1.close()
        file2.close()
        print("File copied successfully.")

except FileNotFoundError:
    print("Error: Input file does not exist.")