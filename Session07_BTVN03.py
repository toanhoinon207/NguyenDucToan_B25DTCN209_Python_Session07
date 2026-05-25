raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "
while True:
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")
    try:
        choice = int(input("Nhập lựa chọn: "))
        if choice == 1:
            print(raw_data)
        elif choice == 2:
            print("\n===== BÁO CÁO NHÂN VIÊN =====")
            staff_list = raw_data.split("|")
            for staff in staff_list:
                info = staff.split(";")
                staff_id = info[0].strip().upper()
                full_name = info[1].strip().title()
                phone = info[2].strip().replace("-", "")
                department = info[3].strip().upper()
                if phone.isdigit():
                    phone = "******" + phone[-4:]
                else:
                    phone = "Invalid Format"
                print(f"ID: {staff_id}")
                print(f"Họ tên: {full_name}")
                print(f"SĐT: {phone}")
                print(f"Phòng ban: {department}")
                print("--------------------")
        elif choice == 3:
            search_id = input("Nhập mã ID cần tìm: ").strip().upper()
            staff_list = raw_data.split("|")
            found = False
            for staff in staff_list:
                info = staff.split(";")
                staff_id = info[0].strip().upper()
                full_name = info[1].strip().title()
                phone = info[2].strip().replace("-", "")
                department = info[3].strip().upper()
                if phone.isdigit():
                    phone = "******" + phone[-4:]
                else:
                    phone = "Invalid Format"
                if staff_id == search_id:
                    print(f"ID: {staff_id}")
                    print(f"Họ tên: {full_name}")
                    print(f"SĐT: {phone}")
                    print(f"Phòng ban: {department}")
                    print("--------------------")
                    found = True
            if found == False:
                print("Không tìm thấy nhân viên")
        elif choice == 4:
            print("Thoát chương trình!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
    except:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")