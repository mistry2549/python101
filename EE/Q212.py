import math, cmath

OMEGA = 5
V = cmath.rect(5,math.radians(0))
XR = 4
Xl =  0 + OMEGA * 0.2 * 1j #1/(1j*OMEGA*(0.1))

iResult = V /(XR + Xl)
vResult = iResult * Xl

(Result_R, Result_Rad) = cmath.polar(iResult)
Result_Deg = math.degrees(Result_Rad)
print("x + jy = ",iResult)
print("r Zeta = ",Result_R,Result_Deg)

(Result_R, Result_Rad) = cmath.polar(vResult)
Result_Deg = math.degrees(Result_Rad)
print("x + jy = ",vResult)
print("r Zeta = ",Result_R,Result_Deg)


