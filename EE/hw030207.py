import math, cmath

z1=5+7j
z2=6-4j
z3=1+3j
V=cmath.rect(50, math.radians(15))

Zt=(z1*z2)/(z1+z2)
I=V/(Zt+z3)

result_I = I
result_I_re, result_I_angles = cmath.polar(I)
result_I_angles = math.degrees(result_I_angles)
print(I)
print(f'{result_I_re} ∠ {result_I_angles}')