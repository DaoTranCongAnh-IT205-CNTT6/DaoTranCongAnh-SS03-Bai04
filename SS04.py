# Phân tích và Đề xuất giải pháp:
# input: Số lượng nhân sự mới (int)
# output: th 1: nhập đúng in ra "ghi nhận thành công"
# th 2: Nhập 0 hoặc âm in ra "vui lòng nhập lại"
# đề xuất giải pháp : while true và while có điều kiện
# chốt phương an: while true vì dễ mở rộng, dễ kiểm soát luồng chương trình
# Triển khai code:

print("--- HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI ---")

while True:

    employee_count = int(input("Vui lòng nhập số lượng nhân sự mới trong tháng này: "))

    if employee_count > 0:
        print("ghi nhận thành công !")
        break
    else:
        print("vui lòng nhập lại !")