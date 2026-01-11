def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_index = i
        for j in range(i+1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]
        print(f"After round {i+1}: {arr}")
    print(f"Sorted list: {arr}")  
    return arr
while True:
    n=int(input("How many interger(5-10): "))
    if 5<= n <=10:
        break
    else:
        print("must be (5-10)")
number=0
list1=[]
for i in range(1,n+1):
    number+=1
    nn=int(input(f"Number {number}: "))
    list1.append(nn)
print(f"Original list: {list1}")
n1=selection_sort(list1)