while True:
    w=int(input('Width (7-10) : '))
    if w >=7 and w<=10:
        break
    else:
        print('Invalid Number !')
while True:
    b=int(input('Border (1-3) : '))
    if b >=1 and b<=3:
        break
    else:
        print('Invalid Number !')

print()
for i in range(1, w+1):
    for j in range(1, w+1):
        if i<=b or i>(w-b) or j <= b or j>(w-b):
            print('*', end='')
        else:
            print(' ', end='')
    print()