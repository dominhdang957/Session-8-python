count = 0
while True: 
    print("=" * 60 )
    print("---- HỆ THỐNG QUẢN LÝ NỘI DUNG TIKTOK -----")
    print("=" * 60)
    print("1. Nhập và phân tích thông tin video.")
    print("2. Chuẩn hóa tên tài khoản.")
    print("3. Kiểm tra tính hợp lệ của hastag.")
    print("4  Tìm kiếm và thay thế từ khóa trong mô tả.")
    print("5. Thoát chương trình.")
    print("=" * 60)
    choice = int(input("Nhập lựa chọn của bạn (1-5): "))
    match choice:
        case 1:
            name_user = input("Nhập vào tên tài khoản người đăng: ")
            title_video = input("Nhập vào tiêu đề của video: ")
            description = input("Nhập mô tả của video: ")
            hastag = input("Nhập vào các danh sách hastag (#fyp,#viral): ")

            # sau khi chuẩn hóa
            name_validated = name_user.strip().lower()
            title_validated = title_video.strip().title()
            description_validated = description.strip()
            length_description = len(description)
            for i in description:
                if i.isalpha():
                    count += 1
            hastag_validated = hastag.strip().split(",")
            length_hastag = hastag.strip().split(",")
            len_hastag = len(length_hastag)
            description_lower = description.lower()
            description_upper = description.upper()
            print(f"Tên Tài khoản:  {name_validated}")
            print("Tiêu đề video: ", title_validated)
            print("Mô tả video: ",description_validated)
            print("Độ dài mô tả: ",length_description)
            print("Độ dài hastag",len_hastag)
            print("ký tự trong mô tả: ",count)
            print("Hastag: ",hastag_validated)
            print(description_lower)
            print(description_upper)
        case 2:
            print(f"Tên tài khoản ban đầu: {name_user}")
            print(f"Tên tài khoản sau khi chuẩn hóa: {"@" +name_validated}")
        case 3: 
            new_hastag = input("Nhập vào một hastag cần kiểm tra: ")
            if len(new_hastag) == 0:
                print("Hastag không được rỗng")
            elif not new_hastag.startswith("#"):
                print("Hastag phải bắt đầu bằng #.")
            elif " " in new_hastag:
                print("Hastag không được chứa khoảng trắng.")
            elif len(new_hastag ) < 2:
                print("Hastag phải có 2 ký tự trở lên.")
            else:
                ishastag = new_hastag[1:]
                is_valid = False
                for i in ishastag:
                    if  not (i.isalpha() or i.isdigit() or i == "_"):
                        is_valid = True
                if is_valid == True:
                    print("Hastag hợp lệ")
                    hastag_validated = hastag_validated+ "," + new_hastag
                else:
                    print("Hastag chỉ nên sử dụng chữ cái ký tự số hoặc #")
        case 4:
            character = input("Nhập từ khóa cần tìm: ")
            new_character = input("Nhập vào từ khóa cần thay thể: ")
            flag = 0
            if character.lower() in description_lower:
                description =  description.replace(character,new_character)
                count_character = description.count(character)
                flag = 1 
            else:
                print("Không tìm thấy từ khóa")
            if flag == 1:
                print(f"Mô tả sau khi thay thế: {description}")
                print(f"Só lần từ khóa xuất hiện: {count_character}")
        case 5:
            print("Thoát chương trình!")
            break
        case _:
            print("Không có chức năng này")
                

            
            
            

            
   