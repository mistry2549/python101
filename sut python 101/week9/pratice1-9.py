import string

print('Using for loop to print A to Z (5 character per line)')
Alphabet= string.ascii_uppercase 
line = 5
space = ' '.join(Alphabet)
for x in range(0, len(space), line*2):
    print(space[x:x+line*2])
t=len(Alphabet)
print(f'Totlal = {t}')