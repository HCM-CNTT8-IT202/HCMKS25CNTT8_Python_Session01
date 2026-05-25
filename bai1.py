# Luồng thực thi chương trình:
# Chương trình in tiêu đề tiếp nhận bệnh nhân.
# Nhân viên nhập:
# name_patient → tên bệnh nhân
# age → tuổi (ép kiểu int)
# symptom → triệu chứng
# Sau đó in phiếu khám bệnh với ba dòng thông tin.

# Vì sao không crash nhưng dữ liệu sai:
# Các biến đều tồn tại và có kiểu hợp lệ (str, int), nên Python không báo lỗi cú pháp hoặc lỗi runtime.
# Tuy nhiên, thứ tự biến trong phần in ra bị đảo lộn:
# → Biến symptom (triệu chứng) lại được in ở vị trí tên bệnh nhân, name_patient (tên) ở vị trí tuổi, và age (tuổi) ở vị trí triệu chứng.
# Đây là lỗi logic, không phải lỗi cú pháp.

# code đúng
print('--- HỆ THỐNG TIẾP NHẬN BỆNH NHÂN ---')
name_patient = input('Nhập tên bệnh nhân: ')
age = int(input('Mời bạn nhập tuổi: '))
symptom = input('Mời bạn nhập triệu chứng bệnh: ')

print('\n--- PHIẾU KHÁM BỆNH ---')
print('Tên bệnh nhân:', name_patient)
print('Tuổi:', age)
print('Triệu chứng:', symptom)
