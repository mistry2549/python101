import math, cmath

w = 10
Xc1 = (0 - 1j)/(w * 0.002)  
Xl1 =  0 + w * 2 * 1j
Xc2 =  (0 - 1j)/(w * 0.004)    
R1=20
R2=50
Z1=R1+Xc1
Z2=R2+Xl1
Z3=(Xc2*Z2)/(Xc2+Z2)
Zall=Z1+Z3

result_Z = Zall

(result_Z_R, result_Z_Rad) = cmath.polar(result_Z)  
result_Z_Deg = math.degrees(result_Z_Rad)

print("Z : x + jy = ", result_Z, "Ω", sep='')  
