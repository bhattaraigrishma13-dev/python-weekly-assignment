num = int(input("Enter a positive number="))
if num > 0:
    factorical = 1
    for i in range(1, num + 1):
        factorical *= i
    print("Factorical is:",factorical)
else:
    print("Invalid input! Please enter a positive integer.")