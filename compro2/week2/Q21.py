t1=(1, 3, 5, 7, 9)
t2=(0, 2, 4, 6, 8)
sum = tuple(sum(items) for items in zip(t1, t2))

print(t1)
print(t2)
print(sum)