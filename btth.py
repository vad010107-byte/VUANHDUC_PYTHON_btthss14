grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]
def display_grades(book):
    print("\n--- BẢNG ĐIỂM HỌC SINH ---")
    print("Mã SV | Tên Học Sinh        | Điểm Toán | Điểm Anh | ĐTB")
    print("-"*100)
    for student in book:
        math_score = student["info"][0]
        english_score = student["info"][1]
        average = (math_score + english_score) / 2

        print(
            f"{student['id']} | "
            f"{student['name']} | "
            f"{math_score} | "
            f"{english_score} | "
            f"{average:.2f}"
        )
    print("-"*100)
def add_student(book):

    while True:
        new_id = input("Nhập mã học sinh mới: ")

        is_exist = False

        for student in book:
            if student["id"] == new_id:
                print(f"Lỗi: Mã học sinh {new_id} đã tồn tại!")
                is_exist = True
                break

        if is_exist == False:
            break

    new_name = input("Nhập tên học sinh: ")
    math_score = float(input("Nhập điểm Toán: "))
    english_score = float(input("Nhập điểm Anh: "))

    new_student = {
        "id": new_id,
        "name": new_name,
        "info": (math_score, english_score)
    }

    book.append(new_student)

    print(f"Thành công: Đã thêm học sinh {new_id} vào hệ thống!")

def update_scores(book):

    update_id = input("Nhập mã học sinh cần cập nhật: ")

    found = False

    for student in book:
        if student["id"] == update_id:

            new_math = float(input("Nhập điểm Toán mới: "))
            new_english = float(input("Nhập điểm Anh mới: "))
            student["info"] = (new_math, new_english)

            print(f"Thành công: Đã cập nhật điểm cho học sinh {update_id}!")
            found = True
            break

    if found == False:
        print("Không tìm thấy học sinh!")
def delete_student(book):

    delete_id = input("Nhập mã học sinh cần xóa: ")

    found = False

    for student in book:
        if student["id"] == delete_id:
            book.remove(student)
            print(f"Thành công: Đã xóa hồ sơ học sinh {delete_id} khỏi hệ thống!")
            found = True
            break

    if found == False:
        print("Không tìm thấy học sinh!")

def main():

    while True:

        print("\n=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===")
        print("1. Xem bảng điểm học sinh")
        print("2. Thêm hồ sơ học sinh mới")
        print("3. Cập nhật điểm số")
        print("4. Xóa hồ sơ học sinh")
        print("5. Thoát chương trình")
        print("================================")

        choice = input("Chọn chức năng (1-5): ")

        if choice == "1":
            display_grades(grade_book)

        elif choice == "2":
            add_student(grade_book)

        elif choice == "3":
            update_scores(grade_book)

        elif choice == "4":
            delete_student(grade_book)

        elif choice == "5":
            print("Cảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!")
            break

        else:
            print("Lựa chọn không hợp lệ!")

main()