while True:
    word = int(input("How many words? (3-5): "))
    if 3 <= word <= 5:
        break
    else:
        print("Invalid number!!!")

# รับคำตามจำนวนที่ผู้ใช้ระบุ
data = []
for i in range(1, word + 1):
    w = input(f"word {i}: ")
    data.append(w)

print("Data in the list:", data)
# ... โค้ดรับคำเข้ามาใน data ตามที่คุยก่อนหน้า

longest_word = max(data, key=len)
print("Longest word is", longest_word)

