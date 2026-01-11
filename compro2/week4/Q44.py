num=[]
num1=0

for i in range(20,44+1):
    if i % 2 == 0:
        num1+=1
        num.append(i)

print('Even number from 20 to 44 :', *num)
print(f'Ther are {num1} even number')
print(f'sum of all even number is {sum(num)}')

n=[]
n1=0

for ii in range(-5, -30, -1):
    if ii % 2 != 0:
        n1+=1
        n.append(ii)

print('\nOdd number from -5 to -30 :', *n)
print(f'Ther are {n1} odd number')
print(f'sum of all odd number is {sum(n)}')
