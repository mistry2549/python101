import math, cmath

omega=1000
z1=5000
z2=2*1000*1j
z3=(0-1j)/((1*10**-6)*omega)

zall=z1+z2+z3
Zt=(zall*zall)/(zall+zall)

result_Zt= Zt
result_Zt_r, result_Zt_angles = cmath.polar(Zt)
result_Zt_angles = math.degrees(result_Zt_angles)

print(f'Zab = {result_Zt_r} ∠ {result_Zt_angles} (rec from {Zt})')