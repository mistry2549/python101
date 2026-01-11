n=[7,2,4,1,5,9,3]
str='ratchasima'
animal=('dog','cat','snake','rabbit')
product={'ruler': 5, 'box': 12, 'book':9}

print(f"The biggest number in n is {max(n)}")
print(f"Smallest number in n is {min(n)}")
print(f"Sum of all number is {sum(n)}")
print(f"Total number in n is {len(n)}")

print(f"Biggest character in str is {max(str)}")

print(f"Smallest character in str is {min(str)}")
print(f"Total character in str is {len(str)}")
print(f"original str = {str}")

print(f"Sorted str = {sorted(str)}")

print(f"Descendinf order in str is {sorted(str, reverse=True)}")
print(f"original of animal = {animal}")
print(f"Sorted animal = {sorted(animal)}")
print(f"Original of product = {product}")
print(f"Sorted product {sorted(product)}")
