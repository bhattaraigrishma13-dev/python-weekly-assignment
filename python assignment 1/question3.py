num = int(input("Enter a number:"))
if num >= 0:
    print("The number is positive")
if num % 2 == 0:
    print("The number is even")
if num >= 0 and num % 2 != 0:
    print("The number is positive odd")
if num <= 0:
    print("The number is negative")
if num <= 0 and num is num % 2 != 0:
    print("The num is negative odd")
