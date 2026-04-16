'''
Program: file_appender.py
Course: FODS
Assignment: 3(Question no.2)
Description: Takes student details as input and appends them to records.csv file.
'''
name = input("Enter student name:")
roll = input("Enter roll number:")
program = input("Enter program:")
year = input("Enter year:")
group = input("Enter group:")
file = open("records.csv", "a")
file.write(name + "," + roll + "," + program + "," + year + "," + group + "\n")
file.close()
print("Record added successfully!")

