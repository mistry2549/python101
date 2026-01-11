def get(a,b):
    a=int(a)
    b=int(b)
    while True:
        n=int(input(f"Enter a number ({a}-{b}): "))
        if a<= n <=b:
            print(f"You enter number {n}")
            break
        else:
            print("Invalid number !!!")