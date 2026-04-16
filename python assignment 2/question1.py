def calculate(a,b):
    print("Sum:", a + b)
    print("Difference:", a-b)
    print("Product:", a*b)
    if b != 0:
        print("Quotient:", a/b)
    else: 
        print("Quotient: Division by zero not allowed")
num1 = int(input("Enter first number:"))
num2 = int(input("Enter second number:"))
calculate(num1,num2)
