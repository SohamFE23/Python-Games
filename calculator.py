##Making calculator 
print("Welcome to my Calculator")
print("""
 _____________________
|  _________________  |
| | Python Calc     | |
| |_________________| |
|  ___ ___ ___   ___  |
| | 7 | 8 | 9 | | + | |
| |___|___|___| |___| |
| | 4 | 5 | 6 | | - | |
| |___|___|___| |___| |
| | 1 | 2 | 3 | | * | |
| |___|___|___| |___| |
| | . | 0 | = | | / | |
| |___|___|___| |___| |
|_____________________|
""")


def add(n1,n2):
    return n1+n2

def subtract(n1,n2):
    return n1-n2

def multiply(n1,n2):
    return n1*n2

def divide(n1,n2):
    if n2 == 0:
        raise ValueError("Cannot divide by zero")
    else:
        return n1/n2

operations={
    '+': add, 
    "-" : subtract , 
    '*':multiply , 
    '/': divide
}

num1=float(input('number1:'))
for symbol in operations:
    print(symbol)
operation=input("Enter the operation (+,-,*,/):")
num2=float(input('number2:'))
answer=operations[operation](num1,num2)
print(f"{num1} {operation} {num2}={answer}")

check=input('Do you want to continue(yes/no)?').lower()




while check == 'yes':
    num1 = answer
    for symbol in operations:
        print(symbol)
    operation=input("Enter the operation (+,-,*,/):")
    num2=float(input('number2:'))
    answer=operations[operation](num1,num2)
    print(f"{num1} {operation} {num2}={answer}")

    check=input('Do you want to continue(yes/no)?').lower()


else:
    print("Thank you for using the calculator")   


