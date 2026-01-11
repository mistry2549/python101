print("Using for loop to draw a character 'X'")
limitt=7
print('-------')
for i in range(limitt):
    for j in range(limitt):
        if i == j or i+j == limitt - 1:
            print('X', end='')
        else:
            print(' ', end='')
    print()

print('-------')
        
