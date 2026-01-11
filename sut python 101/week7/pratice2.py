#find of lenght of square

import math

def circle_square(x):
    radius=x/2

    circumference = 2*math.pi*radius

    return circumference

Width=float(input('Enter the width of the square (centimeter) : '))
print('Total lenght of shaded circumference is', end=" ")
print('%.2f' % circle_square(Width), end=' ')
print('centimeter')