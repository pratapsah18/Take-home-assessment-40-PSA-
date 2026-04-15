"""
Program to read health data from a CSV file
and display scatter plots showing relationships
between different attributes.
"""

import pandas as pd
import matplotlib.pyplot as plt


data = pd.read_csv("health_data.csv")


data["Gender"] = data["Gender"].replace({"Male": 1, "Female": 0})


def create_plot(x, y, x_label, y_label, title):
    plt.scatter(data[x], data[y])
    plt.xlabel(x_label)
    plt.ylabel(y_label)
    plt.title(title)
    plt.show()

create_plot("Weight", "Height", "Weight", "Height", "Weight vs Height")
create_plot("Age", "Height", "Age", "Height", "Age vs Height")
create_plot("Height", "Age", "Height", "Age", "Height vs Age")
create_plot("Gender", "Height", "Gender", "Height", "Gender vs Height")
create_plot("Gender", "Weight", "Gender", "Weight", "Gender vs Weight")