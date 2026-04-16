'''
Program: staff_management.py
Course: FODS
Assignment: 3(Question no.7)
Description: Creates Staff class, stores multiple staff details in staff.csv,
and displays them using exception handling.
'''
class Staff:
    def __init__(self, emp_id, full_name, address, phone_number, marital_status, dependents, salary):
        self.emp_id = emp_id
        self.full_name = full_name
        self.address = address
        self.phone_number = phone_number
        self.marital_status = marital_status
        self.dependents = dependents
        self.salary = salary

    def display(self):
        print("ID:", self.emp_id)
        print("Name:", self.full_name)
        print("Address:", self.address)
        print("Phone:", self.phone_number)
        print("Marital Status:", self.marital_status)
        print("Dependents:", self.dependents)
        print("Salary:", self.salary)
        print("-" * 30)

def add_staff():
    file = open("staff.csv", "a")

    while True:
        print("\nEnter Staff Details:")
        emp_id = input("Enter ID: ")
        name = input("Enter Name: ")
        address = input("Enter Address: ")
        phone = input("Enter Phone: ")
        marital = input("Enter Marital Status: ")
        dependents = input("Enter Dependents: ")
        salary = input("Enter Salary: ")

        file.write(emp_id + "," + name + "," + address + "," + phone + "," + marital + "," + dependents + "," + salary + "\n")

        choice = input("Add more staff? (Yes/no): ")
        if choice.lower() == "no":
            break

    file.close()


def view_staff():
    try:
        file = open("staff.csv", "r")
        lines = file.readlines()

        print("\nStaff Details:\n")

        for line in lines:
            data = line.strip().split(",")
            s = Staff(data[0], data[1], data[2], data[3], data[4], data[5], data[6])
            s.display()

        file.close()

    except FileNotFoundError:
        print("Error: staff.csv file not found!")

add_staff()
view_staff()