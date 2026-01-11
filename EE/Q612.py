import math, cmath
V = cmath.rect(50,math.radians(0))
a = 12
b = 0 - 3j
c = 8 + 6j
A = 2 - 4j
B = 0 + 4j
C = 8 + 0j
Zs = A + B + C
Zx = ((A*B)/Zs) + a
Zy = ((A*C)/Zs) + c
Zz = ((B*C)/Zs) + b
Z = Zx + ((Zy*Zz)/(Zy+Zz))
I = V/Z
(I_R,I_Rad) = cmath.polar(I)
I_Deg = math.degrees(I_Rad)
print("I : x + jy = ",I)
print("I : R , Zeta = ",I_R,I_Deg)