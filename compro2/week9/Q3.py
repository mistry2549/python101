def bainary_search(l,n):
    low, high = 0, len(l)-1
    while low <= high:
        mid = (low+high)//2
        if l[mid] == n:
            return mid
        elif n<l[mid]:
            high=mid-1
        else:
            low=mid+1
    return -1

n = int(input("How many number (5-20): "))
while not (5 <= n <= 20):
    print("Invalid Number!!!")
    n = int(input("How many number (5-20): "))

lst=[]
for i in range(1,n+1):
    num= int(input(f"Number {i}: "))
    while num in lst:
        print("Invalid number!!!")
        num= int(input(f"Number {i}: "))
    lst.append(num)
n1=sorted(lst)
print(f"original data: {lst}")
print(f"Sorted data: {n1}")
n2=int(input(f"Enter number to be search: "))
n3=bainary_search(n1,n2)
if n3 >= 0:
    print(f"Found '{n2}' at index {n3}")
else:
    print(f"cannot find nubmer {n2}")

        
        
