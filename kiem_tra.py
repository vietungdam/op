"""Bộ kiểm thử tự động 4 mục cho Bài 3: CGV Showtimes CLI."""

import copy
import subprocess
import sys
import time

from suat_chieu import book_tickets, get_available_shows, make_shows, sort_shows


def test_1_sort_criteria_and_immutability():
    """Mục 1: Kiểm tra 3 tiêu chí sắp xếp và không sửa lịch gốc."""
    shows = make_shows()
    original = copy.deepcopy(shows)

    # Tiêu chí 1: giờ tăng, phòng tăng
    c1 = sort_shows(shows, 1)
    assert [s[0] for s in c1] == ["S02", "S03", "S05", "S06", "S01", "S04"], c1

    # Tiêu chí 2: ghế giảm, giờ tăng, phòng tăng
    c2 = sort_shows(shows, 2)
    assert [s[0] for s in c2] == ["S02", "S05", "S03", "S06", "S01", "S04"], c2

    # Tiêu chí 3: tên phim A-Z, giờ tăng
    c3 = sort_shows(shows, 3)
    assert [s[0] for s in c3] == ["S02", "S05", "S03", "S01", "S06", "S04"], c3

    # Lịch gốc không bị thay đổi
    assert shows == original, "Lịch gốc bị thay đổi!"

    # Tiêu chí không hợp lệ
    try:
        sort_shows(shows, 5)
        raise AssertionError("Phải báo ValueError khi tiêu chí sai")
    except ValueError as err:
        assert str(err) == "Tiêu chí phải là 1, 2 hoặc 3"
    print("ĐẠT Mục 1: Sắp xếp 3 tiêu chí & không sửa lịch gốc")


def test_2_booking_and_available():
    """Mục 2: Kiểm tra đặt vé, bẫy hết vé và lọc suất còn vé."""
    shows = make_shows()

    # Đặt không phân biệt hoa thường
    updated = book_tickets(shows, "s05", 80)
    assert updated[0] == "S05" and updated[4] == 0

    # Suất về 0 ghế không còn trong danh sách còn vé
    avail = get_available_shows(shows)
    assert "S05" not in [s[0] for s in avail]
    assert "S04" not in [s[0] for s in avail]

    # Báo lỗi không tồn tại
    try:
        book_tickets(shows, "S99", 1)
        raise AssertionError("Phải báo lỗi không có suất")
    except ValueError as err:
        assert str(err) == "Không có suất S99"

    # Báo lỗi hết vé
    try:
        book_tickets(shows, "S04", 1)
        raise AssertionError("Phải báo lỗi hết vé")
    except ValueError as err:
        assert str(err) == "Suất S04 đã hết vé"

    # Báo lỗi số vé vượt quá
    try:
        book_tickets(shows, "S01", 50)
        raise AssertionError("Phải báo lỗi số vé vượt quá")
    except ValueError as err:
        assert str(err) == "Số vé phải từ 1 đến 42"

    print("ĐẠT Mục 2: Đặt vé, bẫy hết vé và lọc suất còn vé")


def test_3_large_dataset():
    """Mục 3: Sắp xếp 20.000 suất cho mỗi tiêu chí dưới 2 giây."""
    large_shows = [
        [f"S{i:05d}", f"Phim {i % 50}", f"{(i % 24):02d}:{(i % 60):02d}", f"P{(i % 10) + 1}", i % 150]
        for i in range(20_000)
    ]
    start = time.perf_counter()
    for crit in (1, 2, 3):
        result = sort_shows(large_shows, crit)
        assert len(result) == 20_000
    elapsed = time.perf_counter() - start
    assert elapsed < 2.0, f"Quá chậm: {elapsed:.2f}s"
    print(f"ĐẠT Mục 3: Xếp 20.000 suất cả 3 tiêu chí trong {elapsed:.3f}s (< 2.0s)")


def test_4_cli_integration():
    """Mục 4: Chạy main.py với chuỗi nhập hợp lệ và dữ liệu sai."""
    inputs = "\n".join([
        "1", "1",      # Xem theo giờ chiếu
        "1", "2",      # Xem theo ghế trống giảm dần
        "1", "5",      # Tiêu chí sai
        "2", "S05", "80",   # Đặt vé thành công
        "2", "S04", "1",    # Suất đã hết vé
        "2", "S99", "1",    # Không có suất
        "2", "S01", "999",  # Số vé vượt quá
        "3",           # Xem suất còn vé
        "9",           # Menu chính sai
        "4",           # Thoát
    ]) + "\n"

    proc = subprocess.run(
        [sys.executable, "main.py"],
        input=inputs,
        text=True,
        capture_output=True,
        check=True,
    )
    out = proc.stdout
    assert "Lỗi: Tiêu chí phải là 1, 2 hoặc 3" in out
    assert "Đã đặt vé suất S05, còn 0 ghế" in out
    assert "Lỗi: Suất S04 đã hết vé" in out
    assert "Lỗi: Không có suất S99" in out
    assert "Lỗi: Số vé phải từ 1 đến 42" in out
    print("ĐẠT Mục 4: Kiểm thử tích hợp CLI main.py")


if __name__ == "__main__":
    test_1_sort_criteria_and_immutability()
    test_2_booking_and_available()
    test_3_large_dataset()
    test_4_cli_integration()
    print("TẤT CẢ 4 MỤC KIỂM TRA ĐỀU ĐẠT!")
