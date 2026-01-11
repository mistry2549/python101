import math, cmath
V = cmath.rect(30,math.radians(0))
a = 0 + 4j
b = 0 - 3j
A = 8 + 5j
B = 5 - 2j
C = 10
Zs = A + B + C
ZX = ((A*B)/Zs) + a
Zy = ((A*C)/Zs) + b
ZZ = ((B*C)/Zs)
Z = ZZ + ((ZX*Zy)/(ZX+Zy))
I = V/Z

(L_R,L_Rad) = cmath.polar(I)
L_Deg = math.degrees(L_Rad)


print("I : x + jy = ",I)
print("I : R , Zeta = ",L_R,L_Deg)