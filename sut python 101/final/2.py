print('Using while loop & break !!!')
start = 11
end = 50
count = 0

while start <= end:
    if start > 45:
        break
    if start % 4 == 0:
        print("##", end=" ")
    else:
        print(start, end=" ")
    count += 1
    start += 1
    if count % 10 == 0:
        print()