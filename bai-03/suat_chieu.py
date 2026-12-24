
"""Lịch suất chiếu trong ngày của CGV: xem theo nhiều tiêu chí bằng sorted và khóa tuple, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã, phim, giờ, phòng, ghế trống] theo thứ tự lên lịch."""
    return [["S01", "Lật Mặt 8", "19:30", 3, 42], ["S02", "Doraemon", "09:15", 1, 120],
            ["S03", "Lật Mặt 8", "09:15", 2, 42], ["S04", "Mai", "21:50", 1, 0],
            ["S05", "Doraemon", "14:00", 2, 80], ["S06", "Mai", "19:30", 1, 42]]


def check_criterion(text):
    """Kiểm tra tiêu chí sắp xếp."""
    criterion = str(text).strip()

    if criterion not in ("1", "2", "3"):
        raise ValueError("Tiêu chí phải là 1, 2 hoặc 3")

    return criterion


def sort_shows(shows, criterion):
    """Trả về danh sách mới đã sắp xếp theo tiêu chí."""
    criterion = check_criterion(criterion)

    if criterion == "1":
        return sorted(shows, key=lambda show: (show[2], show[3]))

    if criterion == "2":
        return sorted(shows, key=lambda show: (-show[4], show[2], show[3]))

    return sorted(shows, key=lambda show: (show[1].casefold(), show[2]))


def find_show(shows, code):
    """Tìm suất chiếu theo mã, không phân biệt chữ hoa và chữ thường."""
    target = str(code).strip().casefold()

    for show in shows:
        if show[0].casefold() == target:
            return show

    raise ValueError(f"Không có suất {str(code).strip().upper()}")


def book(shows, code, seats_text):
    """Đặt vé và trả về mã suất cùng số ghế còn lại."""
    show = find_show(shows, code)

    if show[4] == 0:
        raise ValueError(f"Suất {show[0]} đã hết vé")

    try:
        seats = int(str(seats_text).strip())
    except (ValueError, TypeError):
        raise ValueError(f"Số vé phải từ 1 đến {show[4]}")

    if seats < 1 or seats > show[4]:
        raise ValueError(f"Số vé phải từ 1 đến {show[4]}")

    show[4] -= seats

    return show[0], show[4]


def still_open(shows):
    """Trả về danh sách mới gồm các suất còn ghế, xếp theo giờ."""
    available = [show for show in shows if show[4] > 0]

    return sort_shows(available, "1")
