while True:

    # Nhập số lượng nhân viên

    employee_count = int(input("Nhập số lượng nhân viên: "))

    print()

    # Vòng lặp nhập thông tin nhân viên

    for employee_number in range(1, employee_count + 1):

        print(f"Nhân viên {employee_number}")

        # Nhập tên nhân viên
        employee_name = input("Tên nhân viên: ")

        # Nhập số ngày đi làm
        working_days = int(input("Số ngày đi làm: "))

        # Hiển thị thông tin nhân viên

        print("Thông tin nhân viên:")
        print(f"Tên: {employee_name}")
        print(f"Số ngày đi làm: {working_days}")

        # Đánh giá chuyên cần

        if working_days < 20:
            print("Cần cải thiện chuyên cần")
        else:
            print("Nhân viên chuyên cần tốt")

        print()

    # Hỏi tiếp tục chương trình

    continue_program = input(
        "Tiếp tục chương trình? (y/n): "
    ).lower()

    print()

    # Nếu nhập n thì kết thúc
    if continue_program == "n":
        print("Kết thúc chương trình!")
        break