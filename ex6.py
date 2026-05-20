# 1 Thiết kế kiến trúc & Luồng dữ liệu
# Luồng chương trình
# Hiển thị lời chào
# Lặp:
#     Nhập thông tin nhân viên
#     Kiểm tra dữ liệu bằng while
#     Nếu hợp lệ:
#         In Hồ sơ Nhân sự
#         In Log hệ thống
#     Hỏi:
#         "Tiếp tục nhập? (y/n)"
#     Nếu n:
#         Kết thúc chương trình
# 2 code
print("===== KIOSK HR TỰ PHỤC VỤ =====")

while True:

    print("\n===== NHẬP HỒ SƠ NHÂN VIÊN =====")

    while True:
        employee_id = input("Nhập mã nhân viên (VD: NV001): ")

        if employee_id.strip() == "":
            print("[ERROR] Mã nhân viên không được để trống!")
        else:
            break

    while True:
        full_name = input("Nhập họ tên nhân viên: ")

        if full_name.strip() == "":
            print("[ERROR] Họ tên không được để trống!")
        else:
            break

    while True:
        department = input("Nhập phòng ban (VD: IT, HR, Marketing): ")

        if department.strip() == "":
            print("[ERROR] Phòng ban không được để trống!")
        else:
            break

    while True:
        salary = float(input("Nhập lương cơ bản (>0): "))

        if salary <= 0:
            print("[ERROR] Lương phải lớn hơn 0!")
        else:
            break

    while True:
        kpi_score = float(input("Nhập điểm KPI (1.0 -> 5.0): "))

        if kpi_score < 1.0 or kpi_score > 5.0:
            print("[ERROR] KPI phải từ 1.0 đến 5.0!")
        else:
            break

    print("\n========== HỒ SƠ NHÂN SỰ ==========")
    print("Mã nhân viên :", employee_id)
    print("Họ và tên    :", full_name)
    print("Phòng ban    :", department)
    print("Lương cơ bản :", salary)
    print("Điểm KPI     :", kpi_score)
    print("===================================")

    print("\n========== SYSTEM LOG ==========")
    print("employee_id :", type(employee_id))
    print("full_name   :", type(full_name))
    print("department  :", type(department))
    print("salary      :", type(salary))
    print("kpi_score   :", type(kpi_score))
    print("================================")

    continue_choice = input(
        "\nTiếp tục nhập nhân viên khác? (y/n): "
    )

    if continue_choice == "n" or continue_choice == "N"  :
        break
print("\nĐã đóng hệ thống Kiosk HR!")
