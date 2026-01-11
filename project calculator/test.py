#calculator for begining

import math #Not necessery

def add(x, y):
    return x+y

def minus(x, y):
    return x-y

def multiply(x, y):
    return x*y

def divide(x, y):
    return x/y


print('Welcome to calculator')
print('Start with 1 End with 2')
while True:
    con=int(input())
    if con == 1:
        print('Please select program + - * /')
        con1=input()
        if con1 in ['+', '-', '*', '/']:
            num1=int(input('Enter first number '))
            num2=int(input('Enter seccond number '))
            if con1 == '+':
                r=add(num1,num2)
                print(f"add select {num1}+{num2}={r}")
            elif con1 == '-':
                r=minus(num1,num2)
                print(f"subtract select {num1}-{num2}={r}")
            elif con1 == '*':
                r=multiply(num1,num2)
                print(f"multiply select {num1}*{num2}={r}")
            elif con1 == '/':
                if num2==0:
                    print("can't divide by zero")
                else:
                    r=divide(num1,num2)
                    print(f"divide select {num1}*{num2}={r}")
                
        else:
            print('Did something wrong try again')
    else:
        if con == 2:
            print('Thnak you for use')
            break
        else:
            print('Did some thing wrong try again')
    print('if you want to calculator next 1 Exit 2')