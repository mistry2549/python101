import math , cmath

z1=-3j
z2=5j
z3=1200

zp1=(z1*z3)/(z1+z3)
zall=(zp1*z2)/(zp1/z2)

result_zall= zall

result_zall_Value, result_zall_angles = cmath.polar(zall)
result_zall_angles=math.degrees(result_zall_angles)

print(f'Zth = {result_zall_Value} ∠ {result_zall_angles}')

