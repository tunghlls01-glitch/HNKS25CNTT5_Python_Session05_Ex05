'''
phân tích:
- input: 
    n (int) chọn chưc năng 
    branch	(int)	Số lượng chi nhánh	> 0
    class_room	(int)	Số lượng lớp học của từng chi nhánh	> 0
    students	(int)	Số lượng học viên của từng lớp	≥ 10
- output:
    Tổng số học viên của từng chi nhánh
    Chi nhánh có tổng số học viên cao nhất
    Hướng dẫn sử dụng chương trình
    Thông báo lỗi khi nhập dữ liệu không hợp lệ
- giải pháp vòng lặp:
    dùng while true để nhập đi nhập lại nếu mình nhập sai
    for để nhập từng chi nhánh, từng lớp học chi nhánh
        có continue, break
- luồng xử lý: 
    hiển thị menu, nhập menu chức năng:
        n == 1:
            Nhập số lượng chi nhánh
            Nhập số lớp học từng chi nhánh
            Nhập số học viên từng lớp 
            Tổng học viên từng chi nhánh
            Chi nhánh có số học viên lớn nhất
            Hiển thị báo cáo thống kê
            Quay lại menu chính
        n == 2: 
            hiển thị hướng dẫn 
            Quay lại menu chính
        n == 3: 
            thoát 
'''

while True:
    print("==== MENU ====")
    print("1. Nhập dữ liệu và xem báo cáo thống kê")
    print("2. Xem hướng dẫn sử dụng")
    print("3. Thoát chương trình")
    n = int(input("Mời bạn nhập chức năng: "))
    match n:
        case 1:
            while True:
                branch = int(input("Nhập số lượng chi nhánh: "))
                if branch <= 0:
                    print("Không được nhập số âm hoặc bằng 0")
                    continue
                max_students = 0
                best_branch = 0
                for i in range(branch):
                    print(f"\nChi nhánh {i + 1}")
                    sum_students = 0
                    while True:
                        class_room = int(input("Nhập số lớp học: "))
                        if class_room <= 0:
                            print("Không được nhập số âm hoặc bằng 0")
                            continue
                        for j in range(class_room):
                            print(f"Lớp học {j + 1}")
                            while True:
                                students = int(input("Nhập số lượng học viên: "))
                                if students < 10:
                                    print("Lớp phải có ít nhất 10 học viên")
                                    continue
                                sum_students += students
                                break
                        break
                    print(f"Tổng số học viên của chi nhánh {i + 1}: {sum_students}")
                    if sum_students > max_students:
                        max_students = sum_students
                        best_branch = i + 1
                print("\n===== BÁO CÁO =====")
                print(f"Chi nhánh có tổng số học viên cao nhất: Chi nhánh {best_branch}")
                print(f"Số học viên: {max_students}")
                break
        case 2:
            print("===== HƯỚNG DẪN =====")
            print("1. Chọn chức năng 1 để nhập dữ liệu.")
            print("2. Nhập số lượng chi nhánh.")
            print("3. Nhập số lớp học.")
            print("4. Nhập số học viên từng lớp.")
            print("5. Hệ thống sẽ thống kê tự động.")
        case 3:
            print("Thoát chương trình")
            break
        case _:
            print("Chức năng không hợp lệ")