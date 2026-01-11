n = int(input("How many number (5-20): "))
while not (5 <= n <= 20):
    print("Invalid Number!!!")
    n = int(input("How many number (5-20): "))


lst = [int(input(f'Number {i}: ')) for i in range(1, n+1)]
n1 = int(input("Enter number to be searched: "))

n2=[i for i, num in enumerate(lst) if num == n1]
if n2:
    for i in n2:
        print(f'found number {n1} at index {i}')
    print(f'Total found = {len(n2)}')
else:
    print(f"Cannot find number {n1}")


