print("Creating a dictionary from 1 to n")

n = int(input("Please enter a value of n: "))
v = {}  

for i in range(1, n + 1):
    v[i] = f'{i}{i}{i}'  

print(v)
