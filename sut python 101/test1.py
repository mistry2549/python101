def promotion(a, b, c, d):
    pro=(a // b) * c + (a % b)
    paid=pro*d
    return paid

come=int(input('Set up promotion --- How many COME: '))
pay=int(input('Set up promotion --- How many PAY: '))
customer=int(input('How many customer?: '))
price=int(input('How much per head?: '))

p=promotion(customer, come, pay, price)

print(f'Total payment for {customer} is {p} bath')