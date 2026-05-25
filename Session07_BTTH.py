from datetime import datetime
current_year = datetime.now().year
raw_input = "   nGuyen vaN aN  ;  2004   "
while True:
    print("\n===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa Họ tên và tính Tuổi")
    print("3. Tạo Mã ID và Email tự động")
    print("4. Thoát chương trình")
    print("=====================================")
    try:
        choice = int(input("Nhập lựa chọn của bạn (1-4): "))
        if choice == 1:
            print("Chuỗi dữ liệu gốc hiện tại:")
            print(f"'{raw_input}'")
        elif choice == 2:
            print("\n[KẾT QUẢ CHUẨN HÓA DỮ LIỆU]:")
            info = raw_input.split(";")
            full_name = info[0].strip().title()
            age = current_year - int(info[1].strip())
            print(f"- Họ và tên: {full_name}")
            print(f"- Tuổi hiện tại: {age} tuổi")
        elif choice == 3:
            print("\n=====================================")
            print("          THẺ THÀNH VIÊN MỚI         ")
            print("=====================================")
            info = raw_input.split(";")
            full_name = (info[0].strip().title())
            name_split= full_name.split()
            birth_year = info[1].strip()
            first_name = name_split[0]
            middle_name = name_split[1]
            last_name = name_split[2]
            email = (first_name[0] + middle_name[0] + last_name).lower() + "@company.com"
            member_id = last_name.upper() + birth_year[-2:]
            print(f"Họ và tên   : {full_name}")
            print(f"Mã ID       : {member_id}")
            print(f"Email       : {email}")
            print("=====================================")
        elif choice == 4:
            print("Chương trình đã dừng!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
    except:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")