number = input("ป้อนเบอร์มือ: ")  # เช่น "1234567"

# แปลงเป็น set ของตัวเลขที่มีในเบอร์
digits_in_number = {int(d) for d in number}

# สร้างเซตของเลขที่ควรมี (0-9)
all_digits = set(range(10))

# ตรวจสอบเลขที่ขาด
missing_digits = all_digits - digits_in_number

print(digits_in_number)
if missing_digits:
    print("เลขที่ขาด:", missing_digits)
else:
    print("ครบทุกเลขแล้ว!")
