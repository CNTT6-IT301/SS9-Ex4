"""Chương trình menu dòng lệnh lịch sử xem Galaxy Play. Chạy: python main.py"""
from lich_su_xem import make_history, watch, undo_last, import_old


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GALAXY PLAY - LỊCH SỬ XEM =====")
    print("1. Xem lịch sử")
    print("2. Xem một phim")
    print("3. Xóa mục vừa xem")
    print("4. Nhập mục cũ từ thiết bị khác")
    print("5. Thoát")


def view_history(history):
    """Menu phụ xem lịch sử: mới nhất trước hoặc cũ nhất trước."""
    print("1. Mới nhất trước  2. Cũ nhất trước")
    way = input("Chọn thứ tự: ").strip()
    if way == "1":
        print(history.to_text_backward())
        print(str(history.size) + " mục")
    elif way == "2":
        print(history.to_text())
        print(str(history.size) + " mục")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    history = make_history()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                view_history(history)
            elif choice == "2":
                text = input("Tên phim: ")
                title, dropped = watch(history, text)
                print("Đã ghi " + title + " vào lịch sử.")
                if dropped is not None:
                    print("Đã bỏ mục cũ nhất: " + dropped + ".")
            elif choice == "3":
                title = undo_last(history)
                print("Đã xóa " + title + " khỏi lịch sử.")
            elif choice == "4":
                text = input("Tên phim cũ: ")
                title = import_old(history, text)
                print("Đã nhập " + title + " vào đầu lịch sử.")
            elif choice == "5":
                print("Hẹn gặp lại trên Galaxy Play!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            # lỗi dữ liệu nhập: báo rồi quay lại menu
            print("Lỗi: " + str(error))
        except EOFError:
            # hết dữ liệu nhập thì dừng, không để chương trình báo lỗi
            break


if __name__ == "__main__":
    main()
