"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120], ["S3", "Mắt Biếc 2", "14:00", 5],
            ["S4", "Hoạt hình Tí Hon", "10:45", 0], ["S5", "Lật Mặt 8", "21:50", 42]]


def check_time(text):
    """Giờ dạng HH:MM từ 08:00 đến 23:59; trả chuỗi đã bỏ khoảng trắng."""
    t = text.strip()
    if len(t) != 5 or t[2] != ":" or not t[:2].isdigit() or not t[3:].isdigit():
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    hh, mm = int(t[:2]), int(t[3:])
    if not (8 <= hh <= 23 and 0 <= mm <= 59):
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    return t


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    code_norm = code.strip().upper()
    for show in shows:
        if show[0] == code_norm:
            return show
    raise ValueError(f"Không có suất {code_norm}")


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất; trả mã suất."""
    code_norm = code.strip().upper()
    if not code_norm or any(s[0] == code_norm for s in shows):
        raise ValueError(f"Mã suất trống hoặc đã có: {code_norm}")
    film_clean = film.strip()
    if not film_clean:
        raise ValueError("Tên phim không được để trống")
    time_clean = check_time(time_text)
    seats_str = seats_text.strip()
    if not seats_str.isdigit() or not (0 <= int(seats_str) <= 200):
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")
    shows.append([code_norm, film_clean, time_clean, int(seats_str)])
    return code_norm


def _show_key(show, mode):
    # mode "gio": giờ tăng dần, cùng giờ theo mã; mode "ghe": ghế giảm dần, cùng ghế theo mã
    return (show[2], show[0]) if mode == "gio" else (-show[3], show[0])


def sort_shows(shows, mode):
    """(list MỚI đã xếp, số lượt) bằng Bubble sort có cờ; mode "gio": giờ tăng dần, "ghe": ghế trống giảm dần; cùng khóa theo mã."""
    rows = [s[:] for s in shows]
    n = len(rows)
    if n == 0:
        return rows, 0
    passes = 0
    for i in range(n):
        swapped = False
        passes += 1
        for j in range(n - 1 - i):
            if _show_key(rows[j], mode) > _show_key(rows[j + 1], mode):
                rows[j], rows[j + 1] = rows[j + 1], rows[j]
                swapped = True
        if not swapped:
            break
    return rows, passes


def book(shows, code, qty_text):
    """Đặt qty vé (1 đến 10) cho suất code; trả số ghế còn lại."""
    qty_str = qty_text.strip()
    if not qty_str.isdigit() or not (1 <= int(qty_str) <= 10):
        raise ValueError("Số vé phải từ 1 đến 10")
    show = find_show(shows, code)
    qty = int(qty_str)
    if show[3] < qty:
        raise ValueError(f"Suất {show[0]} chỉ còn {show[3]} ghế")
    show[3] -= qty
    return show[3]
