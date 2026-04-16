def addition(a,b):
    return a + b
def multiplication(a,b):
    return a * b
def division(a,b):
    if b != 0:
        return a/b
    else:
        return "Division by zero not allowed"
def floor_division(a,b):
    if b != 0:
        return a//b
    else: 
        return "Division by zero nt allowed"
def exponentiation(a,b):
    return a ** b

num1 = float(input("Enter the first number:"))
num2 = float(input("Enter the second number:"))

print("\n---Results---")
print(f"Addition: {num1} + {num2} = {addition(num1,num2)}")
print(f"Multiplication: {num1} * {num2} = {multiplication(num1,num2)}")
print(f"Division: {num1} / {num2} = {division(num1,num2)}")
print(f"Floor Division: {num1} // {num2} = {floor_division(num1,num2)}")
print(f"Exponentiation: {num1} ** {num2} = {exponentiation(num1,num2)}")


