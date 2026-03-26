#docstring Question6
"""Program to search for a country in a list and return its index or display 'Not Found in List' if not present."""

print(__doc__)
print()


def find_country(countries, country):
    if country in countries:
        return countries.index(country)
    else:
        return "Not Found in List"

country_list = []
n = int(input("How many countries? "))
for i in range(n):
    country_list.append(input(f"Enter country {i+1}: "))

search = input("Enter country to search: ")
print(find_country(country_list, search))