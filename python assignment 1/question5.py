Sub1 = float(input("Enter marks of subject 1: "))
Sub2 = float(input("Enter marks of subject 2: "))
Sub3 = float(input("Enter marks of subject 3: "))
Sub4 = float(input("Enter marks of subject 4: "))
Sub5 = float(input("Enter marks of subject 5: "))
Sub6 = float(input("Enter marks of subject 6: "))
Total = Sub1 + Sub2 + Sub3 + Sub4 + Sub5 + Sub6
average = Total / 6
percentage = (Total / 600) * 100
if percentage >= 85:
    grade = "Distinction"
elif percentage >= 70:
    grade = "First Division"
elif percentage >= 55:
    grade = "Second Division"
elif percentage >= 45:
    grade = "Third Division"
else:
    grade = "Fail"

print("Total marks:",Total)
print("Average marks:", average)
print("Percentage:", percentage)
print("Grade:", grade)





