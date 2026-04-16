pos_sum = 0
neg_sum = 0

while True:
    print("\n---MENU---")
    print("1. Enter a number")
    print("2. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        num = int(input("Enter a number: "))

        if num >= 0:
            pos_sum += num
        else:
            neg_sum += num

    elif choice == 2:
        break

    else:
        print("Invalid choice!")

print("\nSum of positive numbers:", pos_sum)
print("Sum of negative numbers:", neg_sum)
