# 🔹 Phân tích Input/Output
# Thành phần	             Kiểu dữ liệu đầu vào	        Kiểu dữ liệu mong muốn	        Mô tả
# Mã bệnh nhân	             str	                        str	                            Chuỗi định danh nội bộ (ví dụ: BN999)
# Nhiệt độ cơ thể	         str (từ input())	            float	                        Số thực để phục vụ tính toán y khoa
# Nhịp tim	                 str (từ input())	            int	                            Số nguyên để hiển thị và tính toán nhịp tim trung bình
# code
print("=== HỆ THỐNG CHUẨN HÓA DỮ LIỆU SINH HIỆU ===")
patient_code = input("Nhập mã bệnh nhân (VD: BN999): ")
temperature = float(input("Nhập nhiệt độ cơ thể (°C): "))
heart_rate = int(input("Nhập nhịp tim (nhịp/phút): "))
print("\n--- KẾT QUẢ CHUẨN HÓA DỮ LIỆU ---")
print("Mã bệnh nhân:", patient_code)
print("Nhiệt độ cơ thể:", temperature, "độ C")
print("⇒ Kiểu dữ liệu hệ thống ghi nhận:", type(temperature))
print("Nhịp tim:", heart_rate, "nhịp/phút")
print("⇒ Kiểu dữ liệu hệ thống ghi nhận:", type(heart_rate))
print("----------------------------------")
print("Thông báo: Dữ liệu hợp lệ. Màn hình Monitor đã sẵn sàng kết nối!")
