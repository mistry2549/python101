import math

def square(x):
    return x**2

def triangle(x, y):
    return (0.5)*x*y

def circle(x):
    return math.pi*(x**2)

print('Welcome to area calculator')
print('start with 1 Exit with 2')
while True:
    con=int(input())
    if con == 1:
        print('Square: 1 triangle: 2 circle: 3')
        con1=int(input())
        if con1 in  [1, 2, 3]:
            if con1 == 1:
                print('Enter base')
                base=int(input())
                print('Result', square(base))
            elif con1 == 2:
                print('Enter base')
                base=int(input())
                print('Enter height')
                height=int(input())
                print('Result', triangle(base, height))
            elif con1 == 3:
                print('Enter radius')
                radius=int(input())
                print('Result', circle(radius))
        else:
            print('Did something wrong try again')
    else:
        if con == 2:
            print('Thank you for use')
            break
        else:
            print('Did something wrong try again')
    print('If you want to calculate next 1 End 2')