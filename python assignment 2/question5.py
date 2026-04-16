def student_list(student):
    return sorted(student, reverse=True)
names = ["grishma","garima","dikshya"]
print("Original List:", names)
print("Sorted in Reverse Order:", student_list(names))