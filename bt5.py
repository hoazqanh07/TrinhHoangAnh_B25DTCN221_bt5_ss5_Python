while True:

    print("\n===== MENU =====")
    print("1. Nhập dữ liệu và xem báo cáo")
    print("2. Hướng dẫn sử dụng")
    print("3. Thoát chương trình")

    choice = int(input("Nhập lựa chọn: "))

    if choice == 1:

        number_of_branches = int(input("Nhập số lượng chi nhánh: "))

        max_students = 0
        max_branch = 0

        for branch_index in range(1, number_of_branches + 1):

            print(f"\n===== Chi nhánh {branch_index} =====")

            number_of_classes = int(input("Nhập số lớp học: "))

            total_students = 0

            # Biến kiểm tra có lớp dưới 10 hay không
            has_low_class = False
            
            for class_index in range(1, number_of_classes + 1):

                while True:

                    students = int(
                        input(
                            f"Nhập số học viên lớp "
                            f"{class_index}: "
                        )
                    )

                    if students < 0:
                        print(
                            "Số học viên không hợp lệ. "
                            "Vui lòng nhập lại."
                        )
                    else:
                        break
                    
                total_students += students
                if students < 10:

                    # Đánh dấu có lớp ít học viên
                    has_low_class = True

                    print(
                        f"Lớp {class_index} "
                        f"có dưới 10 học viên"
                    )

            print(
                f"Tổng học viên chi nhánh "
                f"{branch_index}: {total_students}"
            )

            if total_students > max_students:
                max_students = total_students
                max_branch = branch_index

            if has_low_class == False:
                print("Không có lớp nào dưới 10 học viên")

        print(
            f"\nChi nhánh có nhiều học viên nhất: "
            f"Chi nhánh {max_branch}"
        )

    elif choice == 2:
        print("- Chọn chức năng từ menu")
        print("- Nhập số lượng chi nhánh")
        print("- Nhập số lớp")
        print("- Nhập số học viên từng lớp")

    elif choice == 3:

        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ")