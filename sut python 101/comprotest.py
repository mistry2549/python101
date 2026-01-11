#เฉลย ข้อ2 คอมโปร SUT

print('--- Part 1 ---')
n=int(input('Integer (100-999): '))
a=n//100
b=n//10%10
c=n%10
s=a+b+c
print(f'a = {a}, b = {b} and c = {c}')
print(f'sum of {a}, {b} and {c} is {s}')
print('\n--- Part 2 ---')
if a==min(a, b, c) and c==max(a, b, c):
    print('input is', n)
    print('out put is', a, end='')
    print(b, end='')
    print(c)
elif b==min(a, b, c) and a==max(a, b, c):
    print('input is', n)
    print('out put is', b, end='')
    print(c, end='')
    print(a)
elif c==min(a, b, c) and a==max(a, b, c):
    print('input is', n)
    print('out put is', c, end='')
    print(b, end='')
    print(a)
elif a==min(a, b ,c) and b==max(a, b ,c):
    print('input is', n)
    print('out put is', a, end='')
    print(c, end='')
    print(b)
elif b==min(a, b ,c) and c==max(a, b ,c):
    print('input is', n)
    print('out put is', b, end='')
    print(a, end='')
    print(c)
elif c==min(a, b, c) and b==max(a, b, c):
    print('input is', n)
    print('out put is', c, end='')
    print(a, end='')
    print(b)
elif a==b==c:
    print('input is', n)
    print('out put is', a, end='')
    print(b, end='')
    print(c)

