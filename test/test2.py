def fac(n):
    n=int(n)

    print(f"{n}! = ", end='')
    for i in range(n,0,-1):
       
        if i==1:
            print(f"{i}")
        else:
            print(f"{i}*", end='')

r=fac(5)