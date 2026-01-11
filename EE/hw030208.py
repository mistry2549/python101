import math, cmath

omega=1000
z1=2
z2=(5*(10**-3))*1000*1j
z3=(0.2*(10**-3))*1000*1j
z4=4
z5=(0.1*(10**-3))*1000*1j
z45=z4+z5
v=cmath.rect(14.14, math.radians(-60))

z_cal=z1+z2
z_cal_1=z_cal+z45
v_real=z_cal*v
I_real=v_real/z_cal_1

S = v_real*I_real.conjugate()
P = S.real
Q = S.imag
S_abs = abs(S) 
pf = P / S_abs

result_S= S
result_S_re, result_S_angles = cmath.polar(S)
result_S_angles=math.degrees(result_S_angles)

print(f"กำลังเชิงซ้อน S = {S:.2f} or {result_S_re:.2f} ∠ {result_S_angles:.2f} VA")
print(f"กำลังจริง P = {P:.2f} W")
print(f"กำลังรีแอคทีฟ Q = {Q:.2f} VAR")
print(f"กำลังไฟฟ้าปรากฏ S = {S_abs:.2f} VA")
print(f"Power Factor = {pf:.3f}")