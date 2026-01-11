# รับ input จากผู้ใช้
nums = list(map(int, input("Enter numbers separated by space: ").split()))

print("Original list:", nums)

# 1. เพิ่ม 8 และ 4 ต่อท้ายข้อมูล
nums.extend([8, 4])
print("step1; adding 8 and 4 to the end of the list\n", nums)

# 2. แทรก 2 ไปอยู่หลัง 3 และ 6 อยู่หลัง 5
# หาตำแหน่งของ 3 แล้วแทรก 2 หลังจากนั้น (ตำแหน่ง +1)
index_3 = nums.index(3) + 1
nums.insert(index_3, 2)

# หาตำแหน่งของ 5 แล้วแทรก 6 หลังจากนั้น
index_5 = nums.index(5) + 1
nums.insert(index_5, 6)

print("Step2: inserting 2 after 3 and 6 after 5\n", nums)

# 3. ลบ 1 และ 8 ทิ้ง (ถ้ามีหลายตัว จะลบแค่ตัวแรกที่เจอ)
if 1 in nums:
    nums.remove(1)
if 8 in nums:
    nums.remove(8)

print("Step3: removing 1 and 8\n", nums)
