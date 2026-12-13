"""Chương trình menu dòng lệnh đọc báo VnExpress."""
from doc_bao import Reader, visit, go_back, go_forward, history


def show_menu():
    """In menu chính."""
    print()
    print("===== VNEXPRESS - ĐỌC BÁO =====")
    print("1. Xem bài đang đọc")
    print("2. Mở bài")
    print("3. Quay lại")
    print("4. Tiến tới")
    print("5. Xem lịch sử")
    print("6. Thoát")


def show_history_menu():
    """Chọn loại lịch sử cần xem."""
    print("1. Danh sách quay lại được")
    print("2. Danh sách tiến tới được")


def main():
    """Chạy menu liên tục; lỗi thao tác chỉ hiển thị thông báo, không dừng chương trình."""
    reader = Reader()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        try:
            if choice == "1":
                print(f"Đang đọc: {reader.current}")
            elif choice == "2":
                code = input("Mã bài: ")
                print(f"Đang đọc: {visit(reader, code)}")
            elif choice == "3":
                print(f"Đang đọc: {go_back(reader)}")
            elif choice == "4":
                print(f"Đang đọc: {go_forward(reader)}")
            elif choice == "5":
                show_history_menu()
                history_choice = input("Chọn loại lịch sử (1-2): ").strip()
                if history_choice == "1":
                    items = history(reader, "back")
                elif history_choice == "2":
                    items = history(reader, "forward")
                else:
                    print("Lựa chọn không hợp lệ.")
                    continue
                print(", ".join(items) if items else "(trống)")
            elif choice == "6":
                print("Cảm ơn bạn đã đọc VnExpress!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")
        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
