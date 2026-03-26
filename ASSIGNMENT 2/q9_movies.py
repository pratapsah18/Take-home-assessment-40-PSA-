#docstring Question9
"""Program to store details of three movies in a dictionary and display them in a well-formatted manner."""

print(__doc__)
print()


movies = {}

for i in range(1, 4):
    title = input(f"Enter title of movie {i}: ")
    director = input(f"Enter director of movie {i}: ")
    year = input(f"Enter release year of movie {i}: ")
    rating = input(f"Enter rating of movie {i}: ")
    movies[title] = {
        "Director": director,
        "Year": year,
        "Rating": rating
    }

for title in movies:
    print("Title:", title)
    print("Director:", movies[title]["Director"])
    print("Year:", movies[title]["Year"])
    print("Rating:", movies[title]["Rating"])
    print()