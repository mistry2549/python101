
print('Using while loop to print 1-30 !!!')
s=1
e=30
i=0
while s<=e:
    print(f'{s:02}', end=' ')
    i+=1
    s+=1
    if i % 10 == 0:
        print()
    
