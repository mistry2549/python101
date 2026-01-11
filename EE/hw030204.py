import math , cmath

def Z_cal(omega, c):
    z=(0-1j)/(omega*c)
    return z

C1= 70**10^-6
C2= 50**10^-6
C3= 120**10^-6
C4= 20**10^-6
C5= 60**10^-6
omega=1000

Z12=((Z_cal(omega, C1))*Z_cal(omega, C2))/((Z_cal(omega, C1))+Z_cal(omega, C2))
Z35=(Z_cal(omega, C3))+(Z_cal(omega, C5))
Z345=(Z_cal(omega, C4)*Z35)/(Z_cal(omega, C4)+Z35)
Z_all=(Z12*Z345)/(Z12+Z345)

result_Zall= Z_all
Z_all_result, Z_all_angles = cmath.polar(Z_all)
Z_all_angles=math.degrees(Z_all_angles)
print(f'Z = {Z_all_result} ∠ {Z_all_angles} ')
