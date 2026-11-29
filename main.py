a = int(input("Nhap a: "))
b = int(input("Nhap b: "))

print("Tong: ", a + b)
print("Hieu: ", a - b)
print("Tich: ", a * b)
print("Luy thua: ", a ** b)

print("So du:", a % b) if b != 0 else print("Khong the chia cho 0")
