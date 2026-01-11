import math
print("--- Part1 ---")
while True:
    n=int(input("How many interger(5-10): "))
    if 5<= n <=10:
        break
    else:
        print("must be (5-10)")
print("\n--- Part2 ---")
number=0
list1=[]
for i in range(1,n+1):
    number+=1
    nn=int(input(f"Number {number}: "))
    list1.append(nn)

print(f"Number = {list1}")
print("\n--- Part3 ---")
num1=0
even_number=[]
for ii in list1:
    num1+=1
    if ii % 2 == 0:
        print(f"Number {num1} ==> {ii}")
        print(f"    {ii} is add.")
        even_number.append(ii)
    else:
        print(f"Number {num1} ==> {ii}")
        print(f"    {ii} is an odd number and it is not add.")
sum1=sum(even_number)
print(f"Total sum of even number is {sum1}.")