#project week 5 sut funtion print

name=input('NAME : ')
sex=input('SEX (M/F) : ')
number=int(input('NUMBER (1000-9999) : '))
gpa=float(input('GPA : '))

location = '1234567890'

print(location * 4)
print(('%4s%14s%12s%10s') % ('NAME', 'SEX', 'NUMBER', 'GPA'))
print(('%-16s%-9s%-10d%0.3f') % (name, sex, number, gpa))




