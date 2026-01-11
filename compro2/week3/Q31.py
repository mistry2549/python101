num=input("Entaer number separated by comma: ")
s= list(map(int, (num.split(','))))

print("s: ", s)

total = sum(s)
print("Sum of all numbers in s", total)
