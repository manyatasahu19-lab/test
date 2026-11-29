def add(a,b):
    return a + b
def subtract(a,b):
    return a - b
def multiply(a,b):
    return a*b
def divide(a,b):
    return a / b
print("====SIMPLE CALCULATOR====")
print("1. Addition")
print("2. subtraction")
print("3. Multiplication")
print("4. Division")
try:
    choice=int(input("Enter your choice(1,4):"))
    if choice not in [1,2,3,4]:
        print("Invalid choice. Pls choose between 1 and 4")
    else:
        num1 = float(input("Enter the first number:"))
        num2 = float(input("enter the second number:"))
        if choice== 1:
            print("Result:", add(num1,num2))
        elif choice == 2:
            print("result:", subtract(num1,num2))
        elif choice == 3:
            print("result:",multiply(num1,num2))
        elif choice == 4:
            print("result:",divide(num1,num2))
except ValueError:
    print("Invalid input! pls enter numbers only.")
except ZeroDivisionError:
    print("Error! division by zero is not allowed.")