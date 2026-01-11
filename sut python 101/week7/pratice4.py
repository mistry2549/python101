def promotion(a, b, c, d):
    paid = (a // b) * c + (a % b)
    price = paid*d
    return price

come=int(input('Setup promotion --- How many COME: '))
pay=int(input('Setup promotion --- How many PAY: '))
customer=int(input('How many customer?: '))
head=int(input('How much per head?: '))
p=promotion(customer, come, pay, head)
print(f'Total payment for {customer} is {p} bath.')