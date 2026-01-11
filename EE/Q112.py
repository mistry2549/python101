import math, cmath

w = 4
Xr = 5
Xc = (0 - 1j)/(w*0.1)
Vs = cmath.rect(10, math.radians(0))
I = Vs / (Xr + Xc)
V = I * Xc

result_I = I
result_V = V

(result_I_R, result_I_Rad) = cmath.polar(result_I)
(result_V_R, result_V_Rad) = cmath.polar(result_V)

result_I_Deg = math.degrees(result_I_Rad)
result_V_Deg = math.degrees(result_V_Rad)


print("I : x + jy =", result_I)
print("V : x + jy =", result_V)
print("I : R , Zeta =", result_I_R, "A,", result_I_Deg)
print("V : R , Zeta =", result_V_R, "V,", result_V_Deg)