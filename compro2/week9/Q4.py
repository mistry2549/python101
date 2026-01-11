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

s='BANGPRETOY'
lst=[c for c in s]
sorted_lst=sorted(lst)
print(f"Original data: {s}")
print(f"Sorted data: {sorted_lst}")
s1=input("Enter a character to be search: ")
s2=bainary_search(sorted_lst, s1)
if s2 >= 0:
    print(f"Found '{s1}' at index {s2}")
else:
    print(f"cannot find nubmer '{s1}'")
