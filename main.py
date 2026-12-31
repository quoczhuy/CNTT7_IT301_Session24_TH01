"""Chương trình menu dòng lệnh chạy bảng test điểm thưởng Co.opmart. Chạy: python main.py"""
from bang_test import make_cases, money, points_v1, points_v2, add_case, run_table, summary


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CO.OPMART - BẢNG TEST ĐIỂM THƯỞNG =====")
    print("1. Xem bảng test")
    print("2. Thêm dòng test")
    print("3. Chạy bảng với bản đang chạy")
    print("4. Chạy bảng với bản mới")
    print("5. Thoát")


def show_run(name, func, cases):
    """Có sẵn. Chạy bảng test với func, in từng dòng và dòng tổng kết."""
    results = run_table(func, cases)
    for k, (amount, expected, actual, ok) in enumerate(results, 1):
        print("%d. %s | mong đợi %d | thực tế %s | %s" % (k, money(amount), expected, actual, "ĐẠT" if ok else "SAI"))
    passed, total, first = summary(results)
    if first is None:
        print("%s: %d/%d dòng đạt" % (name, passed, total))
    else:
        print("%s: %d/%d dòng đạt, dòng sai đầu tiên: %s" % (name, passed, total, money(first)))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    cases = make_cases()
    amounts = {amount for amount, _ in cases}

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        try:
            if choice == "1":
                for k, (amount, expected) in enumerate(cases, 1):
                    print(f"{k}. {money(amount)} -> {expected} điểm")
                print(f"Có {len(cases)} dòng test")
            elif choice == "2":
                text = input("Dòng test (số tiền và điểm mong đợi): ")
                amount, expected = add_case(cases, amounts, text)
                print(f"Đã thêm dòng {len(cases)}: {money(amount)} -> {expected} điểm")
            elif choice == "3":
                show_run("Bản đang chạy", points_v1, cases)
            elif choice == "4":
                show_run("Bản mới", points_v2, cases)
            elif choice == "5":
                print(f"Bảng có {len(cases)} dòng test. Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as err:
            print(f"Lỗi: {err}")


if __name__ == "__main__":
    main()
