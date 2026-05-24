'''
1. Phân tích và thiết kế giải pháp
    1.1 input/output
        input: nhập số lượng chi nhánh (int), nhập số học viên (int)
        output: hiện thông báo lớp ổn định, lớp cần được nhắc nhở theo dõi, Số học viên không hợp lệ. Vui lòng nhập lại
    1.2. Đề xuất giải pháp
        dùng for lồng, dùng if - elif - else kiểm tra dữ liệu
        bước 1: nhập số lượng chi nhánh
        bước 2: dùng vòng lặp for để duyệt qua từng chi nhánh
        bước 3: mỗi chi nhánh có 2 lớp dùng for duyệt từng lớp
        bước 4: nhập số học viên đi học
        bước 5:
            Nếu số học viên đi học nhỏ hơn 0 => “Số học viên không hợp lệ. Vui lòng nhập lại.”
            Nếu số học viên đi học bằng 0 => “Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.”
            Nếu số học viên đi học lớn hơn bằng 20 => " lớp học ổn định"
            Nếu số học viên đi học nhỏ hơn 20 => "lớp cần được nhắc nhở theo dõi"
    1.3. Thiết kế thuật toán Pseudocode 
        Nhập số lượng chi nhánh
            lặp duyệt chi nhánh
                in tên chi nhánh
                lặp 2 lớp
                    Nhập đến khi nhập đúng

                    nếu < 0:
                        in lỗi
                    ngược lại
                        thoát vòng lặp nhập

                    nếu == 0:
                        in vắng toàn bộ
                        bỏ qua
                    
                    nếu >= 20:
                        in lớp học ổn định
                    ngược lai:
                        In lớp cần được nhắc nhở theo dõi

'''
# 2. Triển khai code
branch_number = int(input("Nhập số lượng chi nhánh: "))

for i in range(1, branch_number + 1):
    print(f"Chi nhánh {i}:")
    class_number = 2
    for j in range(1, class_number + 1):

        while True:
            student_input = int(input(f"Nhập số học viên đi học của lớp {j}: "))

            if student_input < 0:
                print("Số học viên không hợp lệ. Vui lòng nhập lại")
            else:
                break 

        if student_input == 0:
            print("Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái")
            continue
        
        if student_input >= 20:
            print(f"Chi nhánh {i} - Lớp {j}: lớp học ổn định")
        else:
            print(f"Chi nhánh {i} - Lớp {j}: lớp cần được nhắc nhở theo dõi")

        
