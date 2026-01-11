import math, cmath

j = 1j
omega = 2

Zc1 = 1 / (j * omega * 0.25)    
Zl1 = j * omega * 2             
Zl2 = j * omega * 1             
Zc2 = 1 / (j * omega * 0.5)    
R1 = 2

V_source = cmath.rect(8, math.radians(-60))  
I_source = cmath.rect(8, math.radians(-90))  

A11 = 1/Zc1 + 1/R1
A12 = -1/R1
B1 = V_source / Zc1

A21 = -1/R1
A22 = 1/R1 + 1/Zl1 + 1/Zl2 + 1/Zc2
B2 = I_source

D = A11*A22 - A12*A21
D1 = B1*A22 - A12*B2
D2 = A11*B2 - B1*A21

V1 = D1 / D
V2 = D2 / D
V3 = 0  # เป็นจุดอ้างอิง (GND)

i_o = V2 / Zc2

S = V_source * i_o.conjugate()
P = S.real           
Q = S.imag           
S_mag = abs(S)       
PF = P / S_mag       

def polar_str(c):
    mag = abs(c)
    angle_deg = math.degrees(cmath.phase(c))
    return f"{mag:.3f} ∠ {angle_deg:.2f}°"


print(f"V1 = {polar_str(V1)} V")
print(f"V2 = {polar_str(V2)} V")
print(f"V3 = 0 V (GND)")

print(f"i₀ = {polar_str(i_o)} A")

print(f"กำลังจริง (P)      = {P:.3f} W")
print(f"กำลังรีแอคทีฟ (Q) = {Q:.3f} var")
print(f"กำลังเชิงซ้อน (|S|) = {S_mag:.3f} VA")
print(f"Power Factor (PF) = {PF:.3f}")