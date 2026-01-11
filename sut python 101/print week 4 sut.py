# The ASCII Value program 

name = str(input('Enter your name: '))
sex = str(input('Enter your sex: '))
age = float(input('Enter your age: '))
gpa = float(input('Enter your gpa: '))

# แสดงผลข้อมูลที่รับเข้ามา
print("Hello... " + str(name))
print("Your sex is " + str(sex))
print("You are", float(age), end=' ')
print("Years old")
print(('Your gpa is ') + ('%0.6f') % (gpa))
