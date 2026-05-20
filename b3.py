order_perSS = int(input("Nhập số lượng hóa đơn trong ca: "))
value_max = 0
value_min = float('inf')

for i in range(1, order_perSS + 1):
    value = int(input(f"Nhập giá trị hóa đơn thứ {i}: "))
    
    if value > value_max:
        value_max = value        
    if value < value_min:
        value_min = value

print("--- KẾT QUẢ KIỂM TOÁN CA RIKKEI STORE ---")
print(f"Hóa đơn có giá trị cao nhất: {value_max} VND")
print(f"Hóa đơn có giá trị thấp nhất: {value_min} VND")
