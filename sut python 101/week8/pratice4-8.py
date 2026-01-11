silent_gen=range(77, 95)
baby_boomer=range(58, 77)
Gen_x=range(42, 58)
Gen_y=range(26, 42)
Gen_z=range(12, 25)
Gen_alpha=range(0, 12)

print('Check your generation here !!!')
x=int(input('Enter your age: '))
print(f'You are {x} year old.')
if x in silent_gen:
    print(f'You generation is "The Giver (silent gen)"')
elif x in baby_boomer:
    print(f'You generation is "The Loyalist (Baby Boomer)"')
elif x in Gen_x:
    print(f'You generation is "The Life Maker (Gen X)"')
elif x in Gen_y:
    print(f'You generation is "The New Driver (Gen Y)"')
elif x in Gen_z:
    print(f'You generation is "The Digital Native (Gen Z)"')
elif x in Gen_alpha:
    print(f'You generation is "The AI Kids (Gen Alpha)"')
