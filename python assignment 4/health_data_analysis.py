"""
Program: health_data_analysis.py (Question no.5)
Course: FODS
Assignmet: 4
Description: Reads health_data.csv and creates scatter plots for different relationships.
"""
import pandas as pd
import matplotlib.pyplot as plt

try:
    # Read CSV file
    data = pd.read_csv("health_data.csv")

    print("Data Loaded Successfully:\n")
    print(data.head())

    # Scatter Plot 1: Weight vs Height
    plt.figure()
    plt.scatter(data['weight'], data['height'])
    plt.xlabel("Weight")
    plt.ylabel("Height")
    plt.title("Weight vs Height")
    plt.show()

    # Scatter Plot 2: Age vs Weight
    plt.figure()
    plt.scatter(data['age'], data['weight'])
    plt.xlabel("Age")
    plt.ylabel("Weight")
    plt.title("Age vs Weight")
    plt.show()

    # Scatter Plot 3: Height vs Age
    plt.figure()
    plt.scatter(data['height'], data['age'])
    plt.xlabel("Height")
    plt.ylabel("Age")
    plt.title("Height vs Age")
    plt.show()

    # Convert gender to numeric for plotting
    data['gender_num'] = data['gender'].map({'Male': 1, 'Female': 2})

    # Scatter Plot 4: Gender vs Height
    plt.figure()
    plt.scatter(data['gender_num'], data['height'])
    plt.xlabel("Gender (1=Male, 2=Female)")
    plt.ylabel("Height")
    plt.title("Gender vs Height")
    plt.show()

    # Scatter Plot 5: Gender vs Weight
    plt.figure()
    plt.scatter(data['gender_num'], data['weight'])
    plt.xlabel("Gender (1=Male, 2=Female)")
    plt.ylabel("Weight")
    plt.title("Gender vs Weight")
    plt.show()

except FileNotFoundError:
    print("Error: health_data.csv file not found!")

