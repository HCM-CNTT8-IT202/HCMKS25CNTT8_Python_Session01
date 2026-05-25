# 🔹 Phân tích Input/Output
# Thành phần	            Kiểu dữ liệu	        Mô tả
# Họ và tên bệnh nhân	    str	                    Chuỗi ký tự nhập từ bàn phím
# Mã bệnh án	            str                 	Chuỗi định danh nội bộ (ví dụ: BN1024, BA9901)
# Khoa/Phòng khám	        str	                    Chuỗi mô tả nơi bệnh nhân được chuyển tới

# Đầu ra mong muốn:
# Một dòng hiển thị theo định dạng chuẩn:

# Mã
# Bệnh nhân: [Họ tên] - Mã BA: [Mã bệnh án] - Chuyển tới: [Khoa/Phòng khám]
# 🔹 Đề xuất giải pháp
# Sử dụng hàm input() để thu thập dữ liệu từ người dùng.
# Lưu các giá trị vào biến tương ứng.
# Dùng print() để hiển thị phiếu khám bệnh điện tử theo định dạng chuẩn.
# Có thể thêm dòng phân cách hoặc tiêu đề để giao diện CLI chuyên nghiệp hơn.

# 🔹 Thuật toán (Pseudocode)
# Mã
# Bắt đầu chương trình
# In tiêu đề "HỆ THỐNG TIẾP NHẬN BỆNH ÁN"
# Nhập họ tên bệnh nhân → name_patient
# Nhập mã bệnh án → medical_code
# Nhập khoa/phòng khám → department
# In tiêu đề "PHIẾU KHÁM BỆNH ĐIỆN TỬ"
# In "Bệnh nhân: [name_patient] - Mã BA: [medical_code] - Chuyển tới: [department]"
# Kết thúc chương trình

#CODE
print("=== HỆ THỐNG TIẾP NHẬN BỆNH ÁN ===")
name_patient = input("Nhập họ và tên bệnh nhân: ")
medical_code = input("Nhập mã bệnh án (VD: BN1024, BA9901...): ")
department = input("Nhập khoa/phòng khám chỉ định: ")
print("\n=== PHIẾU KHÁM BỆNH ĐIỆN TỬ ===")
print(f"Bệnh nhân: {name_patient} - Mã BA: {medical_code} - Chuyển tới: {department}")
print("=================================")
