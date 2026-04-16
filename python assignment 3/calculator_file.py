'''
Program: calculator_file.py
Course: FODS
Assignment: 3(Question no.3)
Description: Takes a list of integers, performs arithmetic operations,
saves results with date and time, and displays file contents on exit.
'''
from datetime import datetime
file = open("results.txt", "a")
while True:
    nums = input("Enter numbers seperted by space:")
    numbers = list(map(int, nums.split()))
    addition = sum(numbers)
    subtraction = numbers[0]
    for n in numbers[1:]:
        subtraction -= n
    multiplication = 1
    for n in numbers:
        multiplication *= n
    division = numbers[0]
    for n in numbers[1:]:
        if n != 0:
            division /= n
    now = datetime.now()
    file.write(f"\nDate and Time: {now}\n")
    file.write(f"\nNumbers: {numbers}\n")
    file.write(f"\nAddition: {addition}\n")
    file.write(f"\nSubtraction: {subtraction}\n")
    file.write(f"\nMultiplication: {multiplication}\n")
    file.write(f"\nDivision: {division}\n")
    file.write("-" * 30 + "\n")
    choice = input("Do you want to continue? (yes/no):")
    if choice.lower() == "no":
        break
file.close()
print("/nStored Results:/n")
file = open("results.txt", "r")
print(file.read())
file.close()
