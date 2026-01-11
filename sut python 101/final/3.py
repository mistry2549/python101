n=1
while n <= 10:
    print(n%10, end='')
    n+=1
    if n > 10:
        print()
for i in range(1,10):
    for j in range(1,11):
        if j <= i:
            print(j, end='')
        else:
            print(0 if j == 10 else ' ', end='')
    print()