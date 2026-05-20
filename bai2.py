# ở bài này khi số ngày là 0 thì đã có cảnh báo nhưng lại để thư email ngay bên dưới
# do vậy hệ thống vẫn sẽ chạy theo trình tự trên xuống nên sẽ in cả thư chúc mừng vậy nên bài này đang thiếu điều kiện để vòng lặp dừng
# em sửa bằng cách bọc thư chúc mừng vào else có nghĩa là khi nó != 0 thì mới chúc mừng nếu == 0 sẽ in cảnh báo và dừng vòng lặp
print("=== HỆ THỐNG GỬI EMAIL THƯỞNG TẾT ===")
# Vòng lặp chạy đúng 3 lần cho 3 nhân viên
for employee_number in range(1, 4):
    print("--- Đang xử lý nhân viên số", employee_number, "---")
    # Yêu cầu kế toán nhập dữ liệu
    working_days = int(input("Nhập số ngày công trong tháng: "))
    # Kiểm tra điều kiện
    if working_days == 0:
        print("CẢNH BÁO: Nhân viên nghỉ cả tháng. Không xét duyệt thưởng.")
    else:
        bonus_amount = working_days * 200000
        print("-> Đã gửi Email: Chúc mừng nhận được", bonus_amount, "VND tiền thưởng!")
        print("--------------------------------------------------\n")
print("Đã hoàn tất quá trình duyệt thưởng cho 3 nhân viên!")