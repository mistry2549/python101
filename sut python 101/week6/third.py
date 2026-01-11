n=25
f=98.76543210
s='C-TO-PYTHON-2024'

print('n is equal to', n)
print('f is equal to', end=' ')
print(('%0.6f') % (f))
print('s contains "' + s + '"')
print('the lenght of s is', len(s))
e='-'
found=False
for c in s: 
    if c == e: 
        found = True 
        break
if found:
    print('Found "' + e + ('" in string "') + s + ('" at 1'))

print(s[0:8])
print(s[-2])
print(s[5:10])
print(s[-2], end='')
print(s[3], end='')
print(s[6], end='')
print(s[3], end='')