def binary_hexadecimal(binary) :
    decimal_binary = int(binary, 2)
    dicimal_hexadicimal = hex(decimal_binary)
    dicimal_hexadicimal = dicimal_hexadicimal[2:]
    return dicimal_hexadicimal
print('Cover 12-bit binary to hexadecimal...')
bina_ry= input('Enter a 12-bit binary number: ')
main=binary_hexadecimal(bina_ry)
a=bina_ry[0:4]
b=bina_ry[4:8]
c=bina_ry[8:12]
a1=int(a, 2)
b1=int(b, 2)
c1=int(c, 2)
print(f"{bina_ry} = {a} {b} {c}")
print(f"{a} = {a[0]}*(2**3)+{a[1]}*(2**2)+{a[2]}*(2**1)+{a[3]}*(2**0) = {a1} = {hex(a1)}")
print(f"{b} = {b[0]}*(2**3)+{b[1]}*(2**2)+{b[2]}*(2**1)+{b[3]}*(2**0) = {b1} = {hex(b1)}")
print(f"{c} = {c[0]}*(2**3)+{c[1]}*(2**2)+{c[2]}*(2**1)+{c[3]}*(2**0) = {c1} = {hex(c1)}")
print(f"{bina_ry} = {main}")


