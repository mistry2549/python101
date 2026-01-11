import math, cmath
w = 4                 
Xr = 60                
Za = (0 - 1j)/(w * 0.01)  
Zb = (0 + 1j)*(w * 5)     
Z = (Za * Zb)/(Za + Zb)    
V = cmath.rect(20, math.radians(-15))
I = V / (Xr + Z)
V0 = I * Z
result_I = I
result_V0 = V0
(result_I_R, result_I_Rad) = cmath.polar(result_I)
result_I_Deg = math.degrees(result_I_Rad)
(result_V0_R, result_V0_Rad) = cmath.polar(result_V0)
result_V0_Deg = math.degrees(result_V0_Rad)
print("I : x + jy =", result_I)
print("V0 : x + jy =", result_V0)
print("I : Magnitude =", result_I_R, "A, Phase =", result_I_Deg, "°")
print("V0 : Magnitude =", result_V0_R, "V, Phase =", result_V0_Deg, "°")