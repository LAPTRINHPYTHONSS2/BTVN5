# Hệ thống sàng lọc tiền phẫu thuật
print("--- HỆ THỐNG SÀNG LỌC BỆNH NHÂN ---")

try:
    tuoi = int(input("Nhập tuổi: "))
    huyet_ap = int(input("Nhập huyết áp tâm thu: "))
    duong_huyet = int(input("Nhập đường huyết: "))

    # Kiểm tra Edge Case: Dữ liệu âm (theo yêu cầu)
    if tuoi < 0 or huyet_ap < 0 or duong_huyet < 0:
        print("Dữ liệu nhập vào không hợp lệ")
    
    # Xét duyệt phẫu thuật (Logic gộp)
    elif (tuoi < 75) and (90 <= huyet_ap <= 140) and (duong_huyet < 150):
        print("Kết quả: ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
    else:
        print("Kết quả: TỪ CHỐI PHẪU THUẬT")

except ValueError:
    print("Dữ liệu nhập vào không hợp lệ")