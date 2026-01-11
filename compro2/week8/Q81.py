def Bubble_sort(lst):
    n=len(lst)
    step=1
    for i in range(n):
        for j in range(0, n - i - 1):
            if lst[j] > lst[j+1]:
                lst[j], lst[j+1] = lst[j+1], lst[j]
                print(f"After round {step}: {lst}")
                step+=1
    print(f"Sorted List: {lst}")
    return lst
                
s=input("Enter a string: ")
print(f"original string = {s}")
lsts=[]
for i in s:
    lsts.append(i)
s1=sorted(lsts)
print("Using function sorted(): ", s1)
print(f"Convert string to lsit: {s1}\n")
print("Using Bubble Sort")
s2=Bubble_sort(lsts)


