# Phần 1: Phân tích và thiết kế giải pháp
# 1. Phân tích Input / Output
# Dữ liệu đầu vào (Input):

# Chuỗi ký tự thô cố định: raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

# Dữ liệu nhập từ bàn phím của người dùng: Lựa chọn menu (chuỗi), Mã ID cần tìm kiếm (chuỗi).

# Dữ liệu đầu ra (Output):

# Menu tương tác hiển thị trên Console.

# Bảng báo cáo nhân sự đã chuẩn hóa, căn lề vuông vức bằng f-string.

# Thông tin chi tiết của nhân viên được tìm thấy hoặc thông báo lỗi tương ứng.

# 2. Đề xuất giải pháp xử lý
# Phân rã dữ liệu: * Dùng .split("|") để cắt chuỗi gốc thành danh sách các chuỗi thô của từng nhân viên.

# Với mỗi nhân viên, dùng .split(";") để bóc tách 4 trường thông tin: Mã ID, Họ tên, Số điện thoại, Phòng ban.

# Xử lý chuỗi và chuẩn hóa:

# Dùng .strip() loại bỏ khoảng trắng thừa hai đầu cho tất cả các trường dữ liệu.

# Mã ID và Phòng ban: Chuẩn hóa bằng .upper().

# Họ tên: Chuẩn hóa bằng .title().

# Số điện thoại:

# Dùng .replace("-", "") để xóa bỏ toàn bộ dấu gạch ngang.

# Kiểm tra số điện thoại hợp lệ bằng phương thức .isdigit().

# Nếu hợp lệ (True), dùng kỹ thuật cắt chuỗi Slicing lấy 4 ký tự cuối ghép với chuỗi mặt nạ: "******" + phone_clean[-4:]. Nếu không hợp lệ (False), gán giá trị bằng "Invalid Format".

# Cấu trúc dữ liệu lưu trữ: Sử dụng một danh sách (list) chứa các từ điển (dict) để lưu trữ thông tin nhân viên sau khi chuẩn hóa. Cấu trúc này giúp việc tra cứu và tìm kiếm ở Chức năng 3 đạt hiệu suất cao và logic rõ ràng.

# Định dạng bảng hiển thị: Sử dụng f-string kết hợp đặc tả căn lề (ví dụ: {:<10}, {:<20}) để xây dựng khung bảng báo cáo cố định độ rộng.

# 3. Thiết kế thuật toán (Luồng chương trình)
# Bước 1: Khởi tạo biến raw_data. Tạo một vòng lặp while True để duy trì menu liên tục.

# Bước 2: Hiển thị menu 4 chức năng và nhận dữ liệu nhập choice từ người dùng.

# Bước 3: Rẽ nhánh điều kiện if-elif-else dựa trên choice:

# Nếu choice == "1": In chuỗi raw_data.

# Nếu choice == "2": Duyệt qua chuỗi raw_data, bóc tách, chuẩn hóa từng nhân viên theo giải pháp đề xuất rồi nạp vào một danh sách tạm thời. In danh sách này dưới dạng bảng.

# Nếu choice == "3": Yêu cầu nhập ID cần tìm. Chuẩn hóa ID nhập vào bằng .strip().upper(). Duyệt qua danh sách nhân viên đã chuẩn hóa để so sánh. In kết quả tìm thấy hoặc thông báo lỗi.

# Nếu choice == "4": In thông báo thoát và dùng câu lệnh break để dừng vòng lặp.

# Trường hợp còn lại: In thông báo lựa chọn không hợp lệ và lặp lại menu.

# Dữ liệu nhân sự thô ban đầu từ hệ thống CRM cũ
raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

# Khởi tạo danh sách toàn cục để lưu trữ dữ liệu nhân viên sau khi chuẩn hóa
processed_employees = []

# Tiền xử lý dữ liệu ngay khi khởi chạy để sẵn sàng cho việc in báo cáo và tìm kiếm
raw_employee_list = raw_data.split("|")
for raw_emp in raw_employee_list:
    # Tách các trường thông tin dựa trên dấu chấm phẩy
    fields = raw_emp.split(";")
    
    # Làm sạch khoảng trắng và chuẩn hóa định dạng chữ hoa/chữ thường
    emp_id = fields[0].strip().upper()
    full_name = fields[1].strip().title()
    raw_phone = fields[2].strip()
    department = fields[3].strip().upper()
    
    # Xử lý bẫy dữ liệu số điện thoại (Edge Case 1)
    phone_clean = raw_phone.replace("-", "")
    if phone_clean.isdigit():
        # Nếu chỉ gồm chữ số, che 6 ký tự đầu và giữ lại 4 ký tự cuối
        masked_phone = "******" + phone_clean[-4:]
    else:
        # Nếu chứa ký tự chữ hoặc ký tự đặc biệt khác
        masked_phone = "Invalid Format"
        
    # Lưu trữ thông tin đã chuẩn hóa vào một từ điển (dictionary)
    employee_dict = {
        "id": emp_id,
        "name": full_name,
        "phone": masked_phone,
        "dept": department
    }
    processed_employees.append(employee_dict)

# Vòng lặp điều khiển menu tương tác của chương trình
while True:
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")
    print("=====================================")
    
    # Nhận lựa chọn và xóa khoảng trắng thừa nếu có
    user_choice = input("Nhập lựa chọn của bạn (1-4): ").strip()
    
    if user_choice == "1":
        # CHỨC NĂNG 1: Hiển thị dữ liệu gốc
        print("\n--- [DỮ LIỆU GỐC TRÊN HỆ THỐNG] ---")
        print(raw_data)
        
    elif user_choice == "2":
        # CHỨC NĂNG 2: In báo cáo định dạng bảng vuông vức bằng f-string
        print("\n" + "="*66)
        print(f"| {'MÃ ID':<10} | {'HỌ VÀ TÊN':<20} | {'SỐ ĐIỆN THOẠI':<15} | {'PHÒNG BAN':<10} |")
        print("="*66)
        for emp in processed_employees:
            print(f"| {emp['id']:<10} | {emp['name']:<20} | {emp['phone']:<15} | {emp['dept']:<10} |")
        print("="*66)
        
    elif user_choice == "3":
        # CHỨC NĂNG 3: Tìm kiếm nhân viên (Xử lý bẫy nhập liệu - Edge Case 2)
        search_input = input("\nNhập mã nhân viên cần tìm (Ví dụ: emp-002): ")
        
        # Chuẩn hóa từ khóa tìm kiếm của người dùng để tăng tính chính xác khi đối sánh
        search_id_clean = search_input.strip().upper()
        
        # Biến cờ hiệu kiểm tra trạng thái tìm thấy nhân viên
        is_found = False
        
        for emp in processed_employees:
            if emp["id"] == search_id_clean:
                print("\n[ kết quả tìm kiếm ]")
                print(f"-> Mã nhân viên: {emp['id']}")
                print(f"-> Họ và tên:   {emp['name']}")
                print(f"-> Số điện thoại:{emp['phone']}")
                print(f"-> Phòng ban:    {emp['dept']}")
                is_found = True
                break  # Ngừng tìm kiếm khi đã tìm thấy kết quả duy nhất
                
        if not is_found:
            print("\nKhông tìm thấy nhân viên")
            
    elif user_choice == "4":
        # CHỨC NĂNG 4: Thoát chương trình hệ thống
        print("\nThoát chương trình")
        break
        
    else:
        # XỬ LÝ NGOẠI LỆ: Người dùng nhập sai lựa chọn menu (Edge Case 3)
        print("\nLựa chọn không hợp lệ, vui lòng nhập lại!")