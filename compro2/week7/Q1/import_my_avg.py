import my_avg as mavg


l=[3,7,4,5,9,2,1]
t=(1,9,2,8)

result1=mavg.avg(l)
result2=mavg.avg(t)


print(f"The average of list 'l' is {result1:.2f}")
print(f"The average of tuple 't' is {result2:.2f}")