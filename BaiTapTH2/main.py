discount_codes = []
shop_name = ""
product_name = ""
product_description = ""
product_category = ""
keywords = []

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM =====")
    print("1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê")
    print("2. Chuẩn hóa tên Shop")
    print("3. Kiểm tra mã giảm giá hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm")
    print("5. Thoát chương trình")
    print("========================================")

    choice = input("Nhập lựa chọn của bạn (1-5): ")

    if not choice.isdigit() or int(choice) not in range(1, 6):
        print("[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập lại số từ 1 đến 5!")
        continue

    match int(choice):
        case 1:
            shop_name = input("Nhập tên shop: ")
            product_name = input("Nhập tên sản phẩm: ")
            product_description = input("Nhập mô tả sản phẩm: ")
            product_category = input("Nhập danh mục sản phẩm: ")
            keywords_input = input("Nhập danh sách từ khóa (cách nhau bởi dấu phẩy): ")

            shop_name_clean = shop_name.strip()
            product_name_clean = product_name.strip().title()
            product_description_clean = product_description.strip()
            product_category_clean = " ".join(product_category.split()).lower()
            keywords = [kw.strip() for kw in keywords_input.split(",")]
            keywords_clean = [" ".join(kw.split()) for kw in keywords]

            print("\n===== BÁO CÁO THỐNG KÊ SẢN PHẨM =====")
            print(f"Tên shop                          : {shop_name_clean}")
            print(f"Tên sản phẩm                      : {product_name_clean}")
            print(f"Mô tả sản phẩm                    : {product_description_clean}")
            print(f"Độ dài mô tả                      : {len(product_description_clean)} ký tự")
            print(f"Danh mục sản phẩm                 : {product_category_clean}")
            print(f"Danh sách từ khóa                 : {keywords_clean}")
            print(f"Số lượng từ khóa                  : {len(keywords_clean)}")
            print(f"Mô tả (chữ thường)                : {product_description_clean.lower()}")
            print(f"Mô tả (chữ hoa)                   : {product_description_clean.upper()}")

        case 2:
            raw_shop = input("Nhập tên shop cần chuẩn hóa: ")
            normalized = raw_shop.strip().lower()
            normalized = "-".join(normalized.split())
            if not normalized.startswith("shop-"):
                normalized = "shop-" + normalized
            print(f"\nTên shop ban đầu    : {raw_shop}")
            print(f"Tên shop chuẩn hóa  : {normalized}")

        case 3:
            code = input("Nhập mã giảm giá: ")

            if len(code) == 0:
                print("[Lỗi] Mã giảm giá không được rỗng.")
            elif " " in code:
                print("[Lỗi] Mã giảm giá không được chứa khoảng trắng.")
            elif len(code) < 6 or len(code) > 12:
                print("[Lỗi] Mã giảm giá phải có độ dài từ 6 đến 12 ký tự.")
            elif code != code.upper():
                print("[Lỗi] Mã giảm giá phải được viết hoa toàn bộ.")
            elif not code.isalnum():
                print("[Lỗi] Mã giảm giá chỉ được chứa chữ cái và chữ số.")
            elif not code.startswith("SALE"):
                print("[Lỗi] Mã giảm giá phải bắt đầu bằng chuỗi 'SALE'.")
            else:
                print("Mã giảm giá hợp lệ")
                discount_codes.append(code)
                print(f"Danh sách mã giảm giá hiện tại: {discount_codes}")

        case 4:
            if product_description == "":
                print("[Thông báo] Vui lòng nhập dữ liệu sản phẩm ở chức năng 1 trước.")
            else:
                search_kw = input("Nhập từ khóa cần tìm: ")
                replace_kw = input("Nhập từ khóa thay thế: ")
                if search_kw not in product_description:
                    print(f"[Thông báo] Không tìm thấy từ khóa '{search_kw}' trong mô tả sản phẩm.")
                else:
                    count = product_description.count(search_kw)
                    new_description = product_description.replace(search_kw, replace_kw)
                    product_description = new_description
                    print(f"\nSố lần xuất hiện của từ khóa  : {count}")
                    print(f"Mô tả sau khi thay thế        : {new_description}")

        case 5:
            print("Thoát chương trình")
            break