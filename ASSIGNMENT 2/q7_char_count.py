#docstring Question7
"""Program to count the frequency of each character in a sentence excluding spaces using a dictionary."""

print(__doc__)
print()





def key_value(sentence):
    result = {}
    for char in sentence:
        if char != " ":
            if char in result:
                result[char] = result[char] + 1
            else:
                result[char] = 1
    return result

text = input("Enter a sentence: ")
print(key_value(text))