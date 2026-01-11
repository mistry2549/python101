string1=input("Enter a sentence: ")

print(f'"{string1}"')

text=1
digits=0

for i in string1:
    if i.isalpha():
        text+=1
    elif i.isdigit():
        digits+=1

print(f'    contains {text} Letter(s) and {digits} digit(s).')