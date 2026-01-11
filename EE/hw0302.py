import math , cmath

z1=8
z2=6j
z3=12
z4=-16j
v=cmath.rect(20,math.radians(0))

zt1=(z1*z2)/(z1+z2)
zt2=(z3*z4)/(z3+z4)

zall=zt1+zt2

I=v/zall
V1=I*zt1
V2=I*zt2

result_Z= zall
result_I=I
result_V2=V2

radius_Z, angle_Z = cmath.polar(zall)
radius_I, angle_I = cmath.polar(I)
angle_Z = math.degrees(angle_Z)
angle_I = math.degrees(angle_I)
radius_V2, angle_V2 = cmath.polar(V2)
angle_V2 = math.degrees(angle_V2)
radius_V1, angle_V1 = cmath.polar(V1)
angle_V1 = math.degrees(angle_V1)
print(f'Zt = ({radius_Z} ∠ {angle_Z}) Ω')
print(f'It = {radius_I} ∠ {angle_I} A')
print(f'V1 = {radius_V1} ∠ {angle_V1} V')
print(f'V2 = {radius_V2} ∠ {angle_V2} V')

