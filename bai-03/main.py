
"""Chương trình quản lý lịch suất chiếu CGV."""

from suat_chieu import make_shows, sort_shows, book, still_open


def display_shows(shows):
    """Hiển thị danh sách suất chiếu."""
    for index, show in enumerate(shows, start=1):
        print(
            f"{index}. {show[0]} | {show[2]} | "
            f"P{show[3]} | {show[1]} | {show[4]} ghế"
        )


def main():
    """Chương trình chính."""
    shows = make_shows()

    while True:
        print("\n===== CGV SHOWTIMES =====")
        print("1. Xem lịch suất chiếu")
        print("2. Đặt vé")
        print("3. Xem suất còn vé")
        print("4. Thoát")

        choice = input("Chọn chức năng: ").strip()

        if choice == "1":
            criterion = input("Nhập tiêu chí (1: Giờ, 2: Ghế trống, 3: Phim): ")

            try:
                result = sort_shows(shows, criterion)
                display_shows(result)
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "2":
            code = input("Nhập mã suất: ").strip()

            try:
                seats_text = input("Nhập số vé cần đặt: ")
                show_code, remaining = book(shows, code, seats_text)
                print(f"Đã đặt vé suất {show_code}, còn {remaining} ghế")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            display_shows(still_open(shows))

        elif choice == "4":
            print("Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
