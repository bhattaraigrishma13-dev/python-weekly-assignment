'''
Program: learner_details.py
Course: FODS
Assignment: 3(Question no 5)
Description: Creates a Learner class, takes input for attributes,
and displays the learner details.
'''
class Learner:
    def __init__(self,roll_no,full_name,address,enrollment_year,program,group):
        self.roll_no = roll_no
        self.full_name = full_name 
        self.address = address
        self.enrollment_year = enrollment_year
        self.program = program
        self.group = group 
    def display(self):
        print("\nLearner Details:")
        print("Roll No:", self.roll_no)
        print("Full Name:", self.full_name)
        print("Address:", self.address)
        print("Enrollment Year:", self.enrollment_year)
        print("Program:", self.program)
        print("Group:", self.group)
roll = input("Enter Roll No:")
name = input("Enter Full Name:")
address= input("Enter Address:")
year = input("Enter Enrollment Year:")
program= input("Enter Program:")
group= input("Enter Group:")
student = Learner(roll,name,address,year,program,group)
student.display()

        

        
        
        
        


