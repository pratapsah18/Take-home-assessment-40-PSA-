"""
This program loads health data from a CSV file using Pandas,
calculates the Body Mass Index (BMI) for each individual,
and assigns a Health Status category based on their BMI value.
"""
print(__doc__)
 
import pandas as pd
 
health_df = pd.read_csv("health_data.csv")
 

health_df["BMI"] = health_df["Weight"] / health_df["Height"]
 

health_df["BMI"] = health_df["BMI"].round(2)
 

def get_health_status(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi <= 24.9:
        return "Healthy range"
    elif bmi <= 29.9:
        return "Overweight risk"
    elif bmi <= 34.9:
        return "High risk of diabetes/heart disease"
    elif bmi <= 39.9:
        return "Very high risk"
    else:
        return "Critical health condition"
 

health_df["Health_Status"] = health_df["BMI"].apply(get_health_status)
 

print("Health Data with BMI and Health Status:")
print("=" * 60)
print(health_df.to_string(index=False))


 