def get_input():
    s1=[]
    print("Function: get_input() ")
    s=input("Enter a string: ")
    print(f"Original string: {s}")
    for i in s:
        s1.append(i)
    return s1

def selection_sort(arr):
    print("\nFunction: selection_sort()")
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

n=get_input()
n1=selection_sort(n)