import re

chuoi = input("Nhập chuỗi: ")
# Tìm tất cả số nguyên (có thể có dấu - ở trước)
cac_so = [int(x) for x in re.findall(r'-?\d+', chuoi)]

tong_duong = sum(x for x in cac_so if x > 0)
tong_am = sum(x for x in cac_so if x < 0)

print(f"Giá trị dương: {tong_duong}. Giá trị âm: {tong_am}.")