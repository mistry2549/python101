import math , cmath

z1=20+0.02j
z2=80-0.025j

Z_t=(z1*z2)/(z1+z2)

V=cmath.rect(5, math.radians(0))
I=V/Z_t

V0=I*80

result_V0 = V0
result_V0_re, result_V0_angles = cmath.polar(V0)
result_V0_angles = math.degrees(result_V0_angles)
print(f'V0 = {result_V0_re} ∠ {result_V0_angles} ')