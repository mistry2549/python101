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

def power(x, y):
    return x**y

def root(x, y):
    return x**(1/y)

print('Welcome to calculator')
print('Start with 1 End with 2')
while True:
    con=int(input())
    if con == 1:
        print('+:1 -:2 *:3 /:4 ^:5 root:6')
        con1=int(input())
        if con1 in [1, 2, 3, 4, 5, 6]:
            num1=int(input('Enter first number '))
            num2=int(input('Enter seccond number '))
            if con1 == 1:
                print('Result : ', add(num1, num2))
            elif con1 == 2:
                print('Result : ', minus(num1, num2))
            elif con1 == 3:
                print('Result : ', multiply(num1, num2))
            elif con1 == 4:
                print('Result : ', divide(num1, num2))
            elif con1 == 5:
                print('Result : ', power(num1, num2))
            elif con1 == 6:
                print('Result : ', root(num1, num2))      
        else:
            print('Did something wrong try again')
    else:
        if con == 2:
            print('Thnak you for use')
            break
        else:
            print('Did some thing wrong try again')
    print('if you want to calculator next 1 Exit 2')