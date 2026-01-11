import string

print('Using while loop to print z to a (7 character per line)')
alphabet=string.ascii_lowercase
ralphabet=alphabet[::-1]
space='---'.join(ralphabet)
line=28
i=0
while i < len(space):
    print(space[i:i+line-3])
    i += line

print(f'\nTotal = {len(ralphabet)}')
    


