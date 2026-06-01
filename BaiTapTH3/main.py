sender_name = ""
sender_phone = ""
receiver_name = ""
receiver_phone = ""
delivery_note = ""

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB =====")
    print("1. Nhập dữ liệu đơn hàng và xem báo cáo thống kê")
    print("2. Chuẩn hóa mã đơn hàng")
    print("3. Ẩn số điện thoại khách hàng")
    print("4. Tìm kiếm và thay thế từ khóa trong ghi chú giao hàng")
    print("5. Thoát chương trình")
    print("============================================")

    choice = input("Nhập lựa chọn của bạn (1-5): ")

    if not choice.isdigit() or int(choice) not in range(1, 6):
        print("[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập lại số từ 1 đến 5!")
        continue

    match int(choice):
        case 1:
            sender_name = input("Nhập tên người gửi: ")
            sender_phone = input("Nhập số điện thoại người gửi: ")
            pickup_address = input("Nhập địa chỉ lấy hàng: ")
            receiver_name = input("Nhập tên người nhận: ")
            receiver_phone = input("Nhập số điện thoại người nhận: ")
            delivery_address = input("Nhập địa chỉ giao hàng: ")
            delivery_note = input("Nhập ghi chú giao hàng: ")

            sender_name_clean = sender_name.strip().title()
            receiver_name_clean = receiver_name.strip().title()
            pickup_address_clean = " ".join(pickup_address.split())
            delivery_address_clean = " ".join(delivery_address.split())
            delivery_note_clean = delivery_note.strip()

            print("\n===== BÁO CÁO THỐNG KÊ ĐƠN HÀNG =====")
            print(f"Tên người gửi                     : {sender_name_clean}")
            print(f"Tên người nhận                    : {receiver_name_clean}")
            print(f"Địa chỉ lấy hàng                  : {pickup_address_clean}")
            print(f"Địa chỉ giao hàng                 : {delivery_address_clean}")
            print(f"Ghi chú giao hàng                 : {delivery_note_clean}")
            print(f"Độ dài ghi chú                    : {len(delivery_note_clean)} ký tự")
            print(f"Số lượng từ trong ghi chú         : {len(delivery_note_clean.split())}")
            print(f"Ghi chú (chữ thường)              : {delivery_note_clean.lower()}")
            print(f"Ghi chú (chữ hoa)                 : {delivery_note_clean.upper()}")

        case 2:
            raw_code = input("Nhập mã đơn hàng cần chuẩn hóa: ")
            normalized = raw_code.strip().upper()
            normalized = "-".join(normalized.split())
            if not normalized.startswith("GRAB-"):
                normalized = "GRAB-" + normalized
            print(f"\nMã đơn hàng ban đầu   : {raw_code}")
            print(f"Mã đơn hàng chuẩn hóa : {normalized}")

        case 3:
            if sender_phone == "" or receiver_phone == "":
                print("[Thông báo] Vui lòng nhập dữ liệu đơn hàng ở chức năng 1 trước.")
            else:
                is_valid = True

                if len(sender_phone) == 0:
                    print("[Lỗi] Số điện thoại người gửi không được rỗng.")
                    is_valid = False
                elif not sender_phone.isdigit():
                    print("[Lỗi] Số điện thoại người gửi chỉ được chứa chữ số.")
                    is_valid = False
                elif len(sender_phone) != 10:
                    print("[Lỗi] Số điện thoại người gửi phải có đúng 10 ký tự.")
                    is_valid = False

                if len(receiver_phone) == 0:
                    print("[Lỗi] Số điện thoại người nhận không được rỗng.")
                    is_valid = False
                elif not receiver_phone.isdigit():
                    print("[Lỗi] Số điện thoại người nhận chỉ được chứa chữ số.")
                    is_valid = False
                elif len(receiver_phone) != 10:
                    print("[Lỗi] Số điện thoại người nhận phải có đúng 10 ký tự.")
                    is_valid = False

                if is_valid:
                    hidden_sender = sender_phone[:3] + "*" * 5 + sender_phone[-2:]
                    hidden_receiver = receiver_phone[:3] + "*" * 5 + receiver_phone[-2:]
                    print(f"\nSĐT người gửi  : {hidden_sender}")
                    print(f"SĐT người nhận : {hidden_receiver}")

        case 4:
            if delivery_note == "":
                print("[Thông báo] Vui lòng nhập dữ liệu đơn hàng ở chức năng 1 trước.")
            else:
                search_kw = input("Nhập từ khóa cần tìm: ")
                replace_kw = input("Nhập từ khóa thay thế: ")
                if search_kw not in delivery_note:
                    print(f"[Thông báo] Không tìm thấy từ khóa '{search_kw}' trong ghi chú giao hàng.")
                else:
                    count = delivery_note.count(search_kw)
                    delivery_note = delivery_note.replace(search_kw, replace_kw)
                    print(f"\nSố lần xuất hiện của từ khóa      : {count}")
                    print(f"Ghi chú đơn hàng sau khi thay thế : {delivery_note}")

        case 5:
            print("Thoát chương trình")
            break