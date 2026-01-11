def P(n):
    if (n==1 or n==0):
        return False
    for i in range(2,n):
        if((n%i)==0):
            return False
    return True

print("Display prime numbers from 1 to N")
num=int(input("Please enter a value of n: "))

total=0
for i in range(1, num+1):
    if P(i):
        print(i, end=" ")
        total+=1

print(f"\nTotal: {total}")