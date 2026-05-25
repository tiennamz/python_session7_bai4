total_registration = int(input("Nhập số phiếu đăng ký: "))

if total_registration <= 0:
    print("Số lượng phiếu đăng ký không hợp lệ")
    exit()
    
for registration in range(1, total_registration + 1):
    input_user = input("Nhập dữ liệu theo định dạng: (Họ tên học viên | Tên khóa học | Mã học viên | Email): ")
    
    if len(input_user.split("|"))  != 4:
        print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
        continue
    
    full_name = input_user.split("|")[0].strip().title()
    course_name = input_user.split("|")[1].strip().title()
    id_student = input_user.split("|")[2].strip().upper()
    email = input_user.split("|")[3].strip().lower()
    commit = id_student + "_" + course_name.upper()
    if email.find("@") == -1:
        print('Email không hợp lệ. Bỏ qua phiếu này')
        continue
    
    if len(id_student) < 5:
        print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
        continue

    print("===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
    print(f'''
Học viên:{full_name}
Khóa học: {course_name}
Mã học viên: {id_student}
Email: {email}
Mã xác nhận: {commit}
          ''')

'''
- input: 
    + dữ liệu thô chưa qua chuẩn hóa
- output: hiện ra từng loại dữ liệu 
    + tên
    + khóa học 
    + mã sv
    + email
    + mã xác nhận
- các phương thức cần dùng: upper(), len(), title(), split(), lower(), find(), strip()

- Pseudocode
-  yêu cầu nhập số lượng học viên muốn nhập vào
- chạy vòng lặp theo số lượng vừa nhập
- tách theo kí hiệu |
- ktra dữ liệu, nếu k hợp lệ bỏ qua luôn
- xuất kqua

    '''




