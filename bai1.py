#Phân tích lỗi: 
# Cú pháp code hợp lệ nhưng sử dụng sai mục đích
# Dữ liệu đầu ra bị sai do nhầm lẫn khi truyền tham số vào hàm print()
#Sửa lỗi
print(' -- HỆ THỐNG TIẾP NHẬN BỆNH NHÂN -- ');
name_patient = input('Nhập tên bệnh nhân: ');
age = int(input('Mời nhập tuổi: '));
symptom = input('Mời nhập triệu chứng bệnh: ');

print(' -- PHIẾU KHÁM BỆNH -- ');
print('Tên bệnh nhân: ', name_patient);
print('Tuổi: ', age);
print('Triệu chứng: ', symptom);