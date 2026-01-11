def get_input():
    print("Function: get_input()")
    text = input("Enter numbers seperate by comma: ")
    n=[str(x.strip()) for x in text.split(",")]
    print(f"Data in list: {n}")
    return n

def Bubble_sort(lst):
    print("Function: bubble_sort()")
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

numbers = get_input()
n=Bubble_sort(numbers)


