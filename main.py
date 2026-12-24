"""Chương trình CLI quản lý lịch suất chiếu trong ngày của CGV."""

from suat_chieu import (
    book_tickets,
    format_show_line,
    get_available_shows,
    make_shows,
    sort_shows,
)


def print_menu():
    """In menu chính của chương trình."""
    print("===== CGV - LỊCH SUẤT CHIẾU =====")
    print("1. Xem lịch theo tiêu chí")
    print("2. Đặt vé")
    print("3. Xem suất còn vé")
    print("4. Thoát")


def handle_view_by_criterion(shows):
    """Xử lý chức năng 1: Xem lịch theo tiêu chí."""
    print("1. Theo giờ chiếu")
    print("2. Nhiều ghế trống nhất")
    print("3. Theo tên phim")
    raw_choice = input("Chọn tiêu chí (1-3): ").strip()
    try:
        criterion = int(raw_choice)
    except ValueError:
        print("Lỗi: Tiêu chí phải là 1, 2 hoặc 3")
        return

    try:
        sorted_list = sort_shows(shows, criterion)
    except ValueError as err:
        print(f"Lỗi: {err}")
        return

    for idx, show in enumerate(sorted_list, start=1):
        print(format_show_line(idx, show))


def handle_booking(shows):
    """Xử lý chức năng 2: Đặt vé."""
    show_code = input("Mã suất: ").strip()
    raw_qty = input("Số vé: ").strip()
    try:
        qty = int(raw_qty)
    except ValueError:
        print("Lỗi: Số vé phải là số nguyên")
        return

    try:
        updated = book_tickets(shows, show_code, qty)
    except ValueError as err:
        print(f"Lỗi: {err}")
        return

    print(f"Đã đặt vé suất {updated[0]}, còn {updated[4]} ghế")


def handle_view_available(shows):
    """Xử lý chức năng 3: Xem suất còn vé (theo tiêu chí 1)."""
    available = get_available_shows(shows)
    if not available:
        print("Không còn suất chiếu nào còn vé")
        return
    for idx, show in enumerate(available, start=1):
        print(format_show_line(idx, show))


def main():
    """Vòng lặp chính của chương trình CLI."""
    shows = make_shows()
    while True:
        print_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        if choice == "1":
            handle_view_by_criterion(shows)
        elif choice == "2":
            handle_booking(shows)
        elif choice == "3":
            handle_view_available(shows)
        elif choice == "4":
            break
        else:
            print("Lỗi: Vui lòng chọn chức năng từ 1 đến 4")
        print()


if __name__ == "__main__":
    main()
