"""
Program: bmi_calculator.py (Question no.6)
Course: FODS
Assignmet: 4
Description: Reads health_data.csv and creates scatter plots for different relationships.
"""
import pandas as pd
df = pd.read_csv("health_data.csv")
df["BMI"] = df["weight"] / ((df["height"] / 100) ** 2)
def get_health_status(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi <= 24.9:
        return "Healthy range"
    elif 25 <= bmi <= 29.9:
        return "Overweight risk"
    elif 30 <= bmi <= 34.9:
        return "High risk of diabetes/heart disease"
    elif bmi >= 40:
        return "Critical health condition"
    else:
        return "Moderate risk"
df["Health_Status"] = df["BMI"].apply(get_health_status)
print(df)

    

