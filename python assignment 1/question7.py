print("Numbers divisible by 9 but not 6:")
for num in range(1000,2500 + 1):
    if num % 9 == 0 and num % 6 != 0:
        print(num,end=" ")

