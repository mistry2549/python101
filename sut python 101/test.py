# ขนาดของเครื่องหมายกากบาท
size = 7  # ต้องเป็นเลขคี่

for i in range(size):
    for j in range(size):
        if i == j or i + j == size - 1:
            print('X', end='')
        else:
            print(' ', end='')
    print()
