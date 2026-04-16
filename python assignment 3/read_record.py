'''
Program: read_records.py
Course: FODS
Assignment: 3(Question no 1)
Description: Reads student details from records.csv file and displays them.
'''
file = open("records.csv", "r")
lines = file.readlines()
for line in lines[1:]:
    line = line.strip()
    if line == "":
        continue
    data = line.split(",")
    print("Student Name:", data[0])
    print("Roll No:", data[1])
    print("Program:", data[2])
    print("Year:", data[3])
    print("Group:", data[4])
    print("-" * 30)
file.close()