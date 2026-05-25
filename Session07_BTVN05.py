raw_batch = " LAP-VN-23-001 ; mou-us-24-012 ; KEY-vn-23-abc ; lap-JP-22-045 ; MOn-vn-24-099 "
while True:
    try:
        choice = int(input(
"""\n===== HỆ THỐNG GIẢI MÃ DỮ LIỆU KHO HÀNG =====
1. Hiển thị chuỗi mã vạch gốc
2. Giải mã, làm sạch và in báo cáo kiểm kê
3. Tra cứu nhanh theo đuôi Serial
4. Thoát chương trình
Nhập lựa chọn của bạn (1-4): """))
        if choice == 1:
            print(f"\n{raw_batch}")
        elif choice == 2:
            product_code = raw_batch.split(";")
            total_product = 0
            valid = 0
            print("MÃ SP    | XUẤT XỨ  | NĂM SX   | SERIAL   | TRẠNG THÁI")
            for product in product_code:
                product = product.strip().upper()
                info = product.split("-")
                product_type = info[0]
                country = info[1]
                year = "20" + info[2]
                serial = info[3]
                total_product += 1
                if serial.isdigit():
                    status = "Pass"
                    valid += 1
                else:
                    status = "Lỗi Serial - Reject"
                print(f"{product_type:<8} | {country:<8} | {year:<8} | {serial:<8} | {status}")
            print(f"\nĐã giải mã thành công {valid} sản phẩm hợp lệ / Tổng số {total_product} sản phẩm.")
        elif choice == 3:
            search_serial = input("Nhập 2 số cuối của Serial cần tìm: ")
            search_serial = search_serial.strip()
            found = False
            product_list = raw_batch.split(";")
            for product in product_list:
                product = product.strip().upper()
                info = product.split("-")
                product_type = info[0]
                country = info[1]
                year = "20" + info[2]
                serial = info[3]
                if serial[-2:] == search_serial:
                    print(f"Mã SP: {product_type}")
                    print(f"Xuất xứ: {country}")
                    print(f"Năm SX: {year}")
                    print(f"Serial: {serial}")
                    found = True
            if found == False:
                print("Không tìm thấy sản phẩm phù hợp")
        elif choice == 4:
            print("Đóng ca kiểm kho. Chào tạo biệt!")
            break
        else:
            print("Chức năng không tồn tại, vui lòng nhập số từ 1-4!")
    except:
        print("Chức năng không tồn tại, vui lòng nhập số từ 1-4!")
