import math , cmath

v=cmath.rect(10, math.radians(25))
I=cmath.rect(2, math.radians(-30))

Z=v/I

result_Z=Z
result_Z_r, result_Z_angles = cmath.polar(Z)
result_Z_angles = math.degrees(result_Z_angles)

print(f'Zl = {result_Z_r} ∠ {result_Z_angles} ')