# รับความกว้าง
while True:
    width = int(input("Width (7-10): "))
    if 7 <= width <= 10:
        break
    else:
        print("Invalid Number!!!")

# รับความหนา
while True:
    border = int(input("Border (1-3): "))
    if 1 <= border <= 3:
        
        break
    else:
        print("Invalid Number!!!")

# วาดสี่เหลี่ยมกลวงขอบหนา
for i in range(width):
    if i < border or i >= width - border:
        print("*" * width)
    else:
        print("*" * border + " " * (width - 2 * border) + "*" * border)
