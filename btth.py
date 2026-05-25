raw_input = "   nGuyen vaN aN  ;  2004   "
current_year = 2026

menu_text = f"""
===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====
1. Hiển thị chuỗi dữ liệu gốc
2. Chuẩn hóa Họ tên và tính Tuổi
3. Tạo Mã ID và Email tự động
4. Thoát chương trình
=====================================
"""

while True:
    print(menu_text)
    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()

    if choice == '1':
        print(f"Chuỗi dữ liệu gốc: '{raw_input}'")

    elif choice == '2':
        parts = raw_input.split(';')
        name_words = parts[0].strip().split()
        formatted_name = " ".join(name_words).title()
        
        age = current_year - int(parts[1].strip())
        
        output_2 = f"""
---> KẾT QUẢ CHUẨN HÓA:
Họ và Tên : {formatted_name}
Tuổi      : {age} tuổi
"""
        print(output_2)

    elif choice == '3':
        parts = raw_input.split(';')
        name_words = parts[0].strip().split()
        year_str = parts[1].strip()

        last_name = name_words[0]
        first_name = name_words[-1]
        middle_names = name_words[1:-1]

        email_prefix = last_name[0].lower()
        for word in middle_names:
            email_prefix += word[0].lower()
        email_prefix += first_name.lower()
        
        email = f"{email_prefix}@company.com"
        member_id = f"{first_name.upper()}{year_str[-2:]}"
        formatted_name = " ".join(name_words).title()

        member_card = f"""
|THẺ THÀNH VIÊN|
| ID   : {member_id:<27}|
| Tên  : {formatted_name:<27}|
| Email: {email:<27}|
"""
        print(member_card)

    elif choice == '4':
        print("Đang thoát hệ thống... Tạm biệt!")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")