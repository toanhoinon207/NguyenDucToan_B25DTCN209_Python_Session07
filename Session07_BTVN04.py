try:
    number_form = int(input("Nhập số lượng phiếu đăng ký: "))
    if number_form < 0:
        print("Số lượng phiếu đăng ký không hợp lệ")
    else:
        for i in range(number_form):
            print(f"\nNhập phiếu đăng ký {i + 1}")
            raw_input = input()
            info = raw_input.split("|")
            if len(info) != 4:
                print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
                continue
            full_name = info[0].strip().title()
            course = info[1].strip().title()
            student_id = info[2].strip().upper()
            email = info[3].strip().lower()
            confirm_code = (student_id + "_" + course.upper().replace(" ", "-"))
            if "@" not in email:
                print("Email không hợp lệ. Bỏ qua phiếu này")
                continue
            if len(student_id) < 5:
                print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
                continue
            print("\n===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
            print(f"Học viên: {full_name}")
            print(f"Khóa học: {course}")
            print(f"Mã học viên: {student_id}")
            print(f"Email: {email}")
            print(f"Mã xác nhận: {confirm_code}")
except:
    print("Dữ liệu nhập không hợp lệ")
