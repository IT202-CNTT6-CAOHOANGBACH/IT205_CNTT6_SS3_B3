print("—— HỆ THỐNG KHỞI TẠO HỒ SƠ NHÂN SỰ ——")

# Vòng lặp chạy đúng 3 lần cho 3 nhân viên
for employee_number in range(1, 4):
    print("\n—— Đang nhập dữ liệu cho nhân viên số", employee_number, "——")
    
    # Nhập dữ liệu từ HR
    employee_code = input("Nhập Mã nhân viên: ").strip()
    employee_name = input("Nhập Họ và tên nhân viên: ").strip()
    department = input("Nhập Phòng ban công tác: ").strip()
    
    # Kiểm tra dữ liệu hợp lệ
    if not employee_code or not employee_name:
        print("[CẢNH BÁO] Dữ liệu tên hoặc mã không hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên này.")
        continue  # Bỏ qua in phiếu, sang nhân viên tiếp theo
    
    # In Phiếu Hồ sơ Điện tử
    print("\n===== PHIẾU HỒ SƠ NHÂN SỰ ĐIỆN TỬ =====")
    print("Mã nhân viên   :", employee_code)
    print("Họ và tên      :", employee_name)
    print("Phòng ban      :", department)
    print("========================================\n")

print("Đã hoàn tất quá trình khởi tạo hồ sơ cho 3 nhân viên!")
