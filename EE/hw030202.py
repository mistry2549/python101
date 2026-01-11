import cmath , math

def polar_to_rect(mag, deg):
    return mag * cmath.exp(1j * math.radians(deg))

I1 = polar_to_rect(1e-3, -200)            
Vsrc = 20 * polar_to_rect(12, 60)        

G1 = 1 / 40000      
G2 = 1 / 180000      
G3 = 1 / 30000      

A1 = G1 + G2
A2 = -G2
A3 = -G2
A4 = G2 + G3
B1 = I1
B2 = Vsrc

D = A1*A4 - A2*A3
D1 = B1*A4 - A2*B2
D2 = A1*B2 - B1*A3

V1 = D1 / D
V2 = D2 / D

def show_polar(name, val):
    mag = abs(val)
    angle = math.degrees(cmath.phase(val))
    print(f"{name} = {mag:.2f} ∠ {angle:.2f}° V  (rectangular: {val:.2f})")

show_polar("V1", V1)
show_polar("V2", V2)
