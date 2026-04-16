"""
Program: list_slicing.py (Question no. 2)
Course: FODS
Assignmet: 4
Description: Takes at least 12 numbers, sorts them, and performs slicing.
"""
numbers = []

print("Enter at least 12 numbers:")

while len(numbers) < 12:
    num = float(input(f"Enter number {len(numbers) + 1}: "))
    numbers.append(num)
sorted_numbers = sorted(numbers)

print("\nOriginal list:", numbers)
print("Sorted list:", sorted_numbers)
print("Elements from index 3 to 6:", sorted_numbers[3:7])
print("Elements from index 6 to 9:", sorted_numbers[6:10])
print("Elements from index 4 to 10:", sorted_numbers[4:11])