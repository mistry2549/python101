import my_factorial as mf

while True:
    n1=int(input("Enter a number (1-100): "))
    if 1<= n1 <=100:
        break
    else:
        print("Invalid number !!!")

Fac = mf.Fac()
print("Calculate Factorial Using Loop")
f1=Fac.show_fac(n1)
f2=Fac.loop_fac(n1)
print(f'{n1}! = {f2}')
print("Calculate Factorial Using Recursion")
f4=Fac.show_fac(n1)
f3=Fac.cal_fac(n1)
print(f'{n1}! = {f3}')
