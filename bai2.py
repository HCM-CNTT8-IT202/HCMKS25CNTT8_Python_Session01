# Luồng thực thi chương trình:
# Chương trình in tiêu đề “HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN”.
# Người dùng nhập:
# name_patient → tên bệnh nhân
# weight → cân nặng bệnh nhân
# Hệ thống in lại thông tin và kiểm tra kiểu dữ liệu bằng type(weight).
# Đặc điểm của hàm input() trong Python:
# Hàm input() luôn trả về giá trị kiểu chuỗi (str), bất kể người dùng nhập số, chữ hay ký tự đặc biệt.
# Ví dụ: nếu người dùng nhập 65.5, Python vẫn lưu "65.5" (chuỗi), không phải 65.5 (số thực).

# Nguyên nhân lỗi:
# Biến weight được gán trực tiếp từ input() mà không ép kiểu.
# Do đó, khi kiểm tra bằng type(weight), kết quả là <class 'str'>.
# Hệ thống không crash vì chuỗi vẫn hợp lệ, nhưng các phép toán (như tính BMI) sẽ sai vì không thể thực hiện phép chia hoặc nhân với chuỗi.

#code đúng
print("--- HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN ---")
name_patient = input("Nhập tên bệnh nhân: ")
weight = float(input("Nhập cân nặng bệnh nhân (kg): "))

print("\n--- KIỂM TRA DỮ LIỆU LƯU TRỮ ---")
print("Bệnh nhân:", name_patient)
print("Cân nặng đã nhập:", weight)
print("CẢNH BÁO - Kiểu dữ liệu đang lưu là:", type(weight))
