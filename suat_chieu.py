"""Module nghiệp vụ quản lý lịch suất chiếu CGV."""


def make_shows():
    """Tạo danh sách 6 suất chiếu mẫu theo thứ tự lên lịch ban đầu.

    Mỗi suất có cấu trúc: [mã, phim, giờ, phòng, ghế trống]
    """
    return [
        ["S01", "Lật Mặt 8", "19:30", "P3", 42],
        ["S02", "Doraemon", "09:15", "P1", 120],
        ["S03", "Lật Mặt 8", "09:15", "P2", 42],
        ["S04", "Mai", "21:50", "P1", 0],
        ["S05", "Doraemon", "14:00", "P2", 80],
        ["S06", "Mai", "19:30", "P1", 42],
    ]


def sort_shows(shows, criterion):
    """Sắp xếp danh sách suất chiếu theo tiêu chí bằng sorted() với khóa tuple.

    Không làm thay đổi danh sách gốc và không dùng reverse=True hay list.sort().

    Args:
        shows: Danh sách các suất chiếu.
        criterion: Số nguyên 1, 2 hoặc 3:
            1 - Giờ tăng dần, cùng giờ phòng tăng dần.
            2 - Ghế trống giảm dần, cùng ghế giờ tăng dần, cùng giờ phòng tăng dần.
            3 - Tên phim A-Z, cùng phim giờ tăng dần.

    Returns:
        Danh sách mới đã sắp xếp.

    Raises:
        ValueError: Nếu tiêu chí không thuộc {1, 2, 3}.
    """
    if criterion == 1:
        return sorted(shows, key=lambda s: (s[2], s[3]))
    if criterion == 2:
        return sorted(shows, key=lambda s: (-s[4], s[2], s[3]))
    if criterion == 3:
        return sorted(shows, key=lambda s: (s[1].lower(), s[2]))
    raise ValueError("Tiêu chí phải là 1, 2 hoặc 3")


def find_show(shows, show_code):
    """Tìm suất chiếu theo mã suất (không phân biệt hoa thường)."""
    target = show_code.strip().lower()
    for show in shows:
        if show[0].lower() == target:
            return show
    return None


def book_tickets(shows, show_code, quantity):
    """Đặt vé cho một suất chiếu.

    Args:
        shows: Danh sách các suất chiếu.
        show_code: Mã suất chiếu cần đặt.
        quantity: Số lượng vé cần đặt.

    Returns:
        Suất chiếu đã được cập nhật số ghế trống.

    Raises:
        ValueError: Nếu không có suất, suất đã hết vé, hoặc số vé không hợp lệ.
    """
    code_clean = show_code.strip()
    show = find_show(shows, code_clean)
    if show is None:
        raise ValueError(f"Không có suất {code_clean}")

    if show[4] == 0:
        raise ValueError(f"Suất {show[0]} đã hết vé")

    if not isinstance(quantity, int) or quantity < 1 or quantity > show[4]:
        raise ValueError(f"Số vé phải từ 1 đến {show[4]}")

    show[4] -= quantity
    return show


def get_available_shows(shows):
    """Trả về danh sách các suất còn vé (ghế trống > 0), sắp xếp theo tiêu chí 1."""
    available = [s for s in shows if s[4] > 0]
    return sort_shows(available, 1)


def format_show_line(index, show):
    """Định dạng một dòng hiển thị suất chiếu."""
    return f"{index}. {show[0]} | {show[2]} | {show[3]} | {show[1]} | {show[4]} ghế"
