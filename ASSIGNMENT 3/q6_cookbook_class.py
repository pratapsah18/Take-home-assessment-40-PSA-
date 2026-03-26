#docstring Question6
"""Program to manage dishes using Dish and Cookbook classes."""

print(__doc__)
print()



class Dish:
    def __init__(self):
        self.dish_id = ""
        self.dish_name = ""
        self.ingredients = ""
        self.instructions = ""

class Cookbook:
    def __init__(self):
        self.dishes = []

    def add_dish(self, dish):
        self.dishes.append(dish)

    def show_dishes(self):
        print("\nCookbook Dishes:")
        for d in self.dishes:
            print("Dish ID:", d.dish_id)
            print("Dish Name:", d.dish_name)
            print("Ingredients:", d.ingredients)
            print("Instructions:", d.instructions)
            print("--------------------")

cookbook = Cookbook()

n = int(input("How many dishes do you want to add? "))

for i in range(n):
    dish = Dish()
    dish.dish_id = input("Enter dish ID: ")
    dish.dish_name = input("Enter dish name: ")
    dish.ingredients = input("Enter ingredients: ")
    dish.instructions = input("Enter instructions: ")
    cookbook.add_dish(dish)

cookbook.show_dishes()