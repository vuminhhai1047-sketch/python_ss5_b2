branch_count = int( input("Nhập so lượng chi nhanh: "))
class_count = int(input( "Nhập số lớp học của moi chi nhanh: "))

total_students = 0

for branch in range(1, branch_count + 1):
    print(f"\nChi nhanh {branch}")

    for classroom in range(1, class_count + 1):
        student_count = int( input(f"Nhập so học vien lop {classroom}: "))
        total_students += student_count

    print(f"Chi nhánh {branch}: {total_students} học viên")

# Lỗi ở đây là số học sinh của 3 chi nhanh bị cộng dòn vào đến cuối cùng , biến tổng số sinh viên chưa2 được reset nên dẫn đến lỗi 
# Giải thích : 
# lần đầu là 83 học sinh rồi tiếp theo nó sẽ cộng dồn liên tục với tổng số học sinh của nhánh 2 dẫn đến tổng là 143 và lần 3  công thêm số sinh viên của nhánh 3 khiến số hsinh tổng lên 240 

# code :

branch_count = int( input("Nhập so lượng chi nhanh: "))
class_count = int(input( "Nhập số lớp học của moi chi nhanh: "))



for branch in range(1, branch_count + 1):
    print(f"\nChi nhanh {branch}")
    total_students = 0
    for classroom in range(1, class_count + 1):
        student_count = int( input(f"Nhập so học vien lop {classroom}: "))
        total_students += student_count

    print(f"Chi nhánh {branch}: {total_students} học viên")