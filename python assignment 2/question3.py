def is_armstrong(num_str):
    num = int(num_str)
    n = len(num_str)
    total = 0
    for digit in num_str:
        total += int(digit) ** n
    if total == num:
        return True
    else:
        return False
number = input("Enter a number:")
if is_armstrong(number):
    print(f"{number} is an Armstrong number")
else: 
    print(f"{number} is NOt an Armstrong number")

