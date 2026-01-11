num=int(input('Enter a number (1000-9999): '))
num1=num // 1000
num2=num // 100 % 10
num3=num // 10 % 10
num4=num % 10
minnumber=min(num1, num2, num3, num4)

print(f"You entered number {num}.")
print(f'Number {num} is sperated to {num1}, {num2}, {num3} and {num4}.')
print(f'The smallest number is {minnumber}.')

