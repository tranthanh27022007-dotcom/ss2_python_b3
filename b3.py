name = input('Nhập vào tên bệnh nhân: ')
age = int(input('Nhập vào tuổi bệnh nhân: '))

if name.strip() == '':
    print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")

elif age < 0 or age > 150:
    print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")


if age < 6:
    ket_qua = ("ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi.")
elif age > 80:
    ket_qua = ("ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa.")
else:
    ket_qua = ("KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh.")

print ('---- Thông tin bệnh nhân ----')
print ('Họ và tên bệnh nhân: ',name)
print ('Tuổi bệnh nhân: ',age)
print ('Kết quả phân luồng: ', ket_qua)