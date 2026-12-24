# Phân Tích & Thiết Kế — Hệ Thống Lịch Suất Chiếu Trong Ngày Của CGV

## 1. Input / Output của từng chức năng và luồng chương trình

### Chức năng 1 — Xem lịch theo tiêu chí
- **Input:** Số nguyên `criterion` ∈ `{1, 2, 3}` do người dùng chọn ở menu phụ.
- **Output (thường):** In danh sách 6 suất chiếu theo thứ tự đã sắp xếp; lịch gốc **không bị thay đổi**.
- **Xử lý bẫy:**
  - *Bẫy 1 (Cùng ghế trống):* Các suất cùng 42 ghế (`S03`, `S06`, `S01`) giữ giờ tăng dần (`09:15` → `19:30`), cùng giờ thì phòng tăng dần (`P1` → `P3`).
  - *Bẫy 2 (Cùng giờ):* `S02` (`P1`) đứng trước `S03` (`P2`) ở `09:15`; `S06` (`P1`) đứng trước `S01` (`P3`) ở `19:30`.
  - *Bẫy 3 (Không sửa lịch gốc):* Dùng `sorted()`, trả về danh sách mới.
  - *Nhập sai tiêu chí (ví dụ `5`, `abc`):* In `Lỗi: Tiêu chí phải là 1, 2 hoặc 3` và quay lại menu chính.

### Chức năng 2 — Đặt vé
- **Input:** `mã suất` (không phân biệt hoa thường) và `số vé` (số nguyên).
- **Output (thường):** Giảm số ghế trống tương ứng và in `Đã đặt vé suất <mã>, còn <n> ghế`.
- **Xử lý bẫy:**
  - Không tìm thấy mã suất → `Lỗi: Không có suất <mã>`.
  - Suất đã có 0 ghế → `Lỗi: Suất <mã> đã hết vé`.
  - Số vé < 1 hoặc > ghế trống → `Lỗi: Số vé phải từ 1 đến <ghế trống>`.

### Chức năng 3 — Xem suất còn vé
- **Input:** Không cần nhập thêm.
- **Output:** Danh sách các suất có `ghế trống > 0`, sắp xếp theo tiêu chí 1 (giờ tăng, phòng tăng).
- **Bẫy 4 (Hết vé):** Suất `S04` (0 ghế ban đầu) và `S05` (sau khi đặt hết 80 ghế) bị loại khỏi danh sách hiển thị.

### Chức năng 4 — Thoát
- Kết thúc vòng lặp menu chính.

### Luồng chương trình (Mã giả)
```text
Khởi tạo shows = make_shows()
Lặp vô hạn:
    In menu chính (1-4)
    Đọc choice
    Nếu choice == "1":
        In menu phụ tiêu chí (1-3), đọc criterion
        Thử sort_shows(shows, criterion) -> In kết quả hoặc bắt ValueError in "Lỗi: ..."
    Ngược lại nếu choice == "2":
        Đọc mã suất, số vé
        Thử book_tickets(shows, mã, số vé) -> In "Đã đặt vé..." hoặc bắt ValueError in "Lỗi: ..."
    Ngược lại nếu choice == "3":
        Lọc shows còn ghế > 0 -> sắp xếp theo tiêu chí 1 -> In kết quả
    Ngược lại nếu choice == "4":
        Thoát vòng lặp
    Ngược lại:
        In thông báo chọn lại từ 1 đến 4
```

---

## 2. Khóa tuple của từng tiêu chí & chạy tay tiêu chí 2

Python so sánh hai tuple theo **thứ tự từ điển (lexicographical order)**:
- So sánh phần tử đầu tiên (chỉ số `0`). Nếu khác nhau thì dừng và trả kết quả ngay.
- Nếu bằng nhau, tiếp tục so sánh phần tử thứ hai (chỉ số `1`), cứ thế cho đến hết tuple.

Khóa tuple cho từng tiêu chí:
- **Tiêu chí 1 (giờ tăng, phòng tăng):** `(s[2], s[3])` → `(giờ, phòng)`
- **Tiêu chí 2 (ghế giảm, giờ tăng, phòng tăng):** `(-s[4], s[2], s[3])` → `(-ghế_trống, giờ, phòng)`
- **Tiêu chí 3 (tên phim A-Z, giờ tăng):** `(s[1].lower(), s[2])` → `(tên_phim, giờ)`

### Chạy tay tiêu chí 2 trên 6 suất mẫu

| Suất | Phim | Giờ | Phòng | Ghế trống | Khóa tuple `(-ghế, giờ, phòng)` |
|---|---|---|---|---|---|
| S01 | Lật Mặt 8 | 19:30 | P3 | 42 | `(-42, "19:30", "P3")` |
| S02 | Doraemon | 09:15 | P1 | 120 | `(-120, "09:15", "P1")` |
| S03 | Lật Mặt 8 | 09:15 | P2 | 42 | `(-42, "09:15", "P2")` |
| S04 | Mai | 21:50 | P1 | 0 | `(0, "21:50", "P1")` |
| S05 | Doraemon | 14:00 | P2 | 80 | `(-80, "14:00", "P2")` |
| S06 | Mai | 19:30 | P1 | 42 | `(-42, "19:30", "P1")` |

**Thứ tự kết quả tăng dần theo khóa tuple:**
1. `S02` — `(-120, "09:15", "P1")`
2. `S05` — `(-80, "14:00", "P2")`
3. `S03` — `(-42, "09:15", "P2")`
4. `S06` — `(-42, "19:30", "P1")`
5. `S01` — `(-42, "19:30", "P3")`
6. `S04` — `(0, "21:50", "P1")`

---

## 3. Vì sao khóa `(ghế trống, giờ, phòng)` với `reverse=True` cho sai thứ tự?

Khi dùng `reverse=True`, Python đảo ngược **toàn bộ** thứ tự so sánh của mọi thành phần trong tuple (ghế, giờ và phòng đều bị giảm dần).

Ở nhóm cùng 42 ghế (`S03`, `S06`, `S01`):
- **Thứ tự đúng mong muốn:** `S03` (`09:15`, `P2`) → `S06` (`19:30`, `P1`) → `S01` (`19:30`, `P3`).
- **Kết quả sai khi dùng `reverse=True`:** `S01` (`19:30`, `P3`) → `S06` (`19:30`, `P1`) → `S03` (`09:15`, `P2`).

Nguyên nhân: giờ muộn (`19:30`) và phòng lớn (`P3`) bị đẩy lên trước giờ sớm (`09:15`) và phòng nhỏ (`P1`). Do đó, ta phải dùng dấu trừ `-s[4]` chỉ trên trường số ghế trống thay vì `reverse=True`.

---

## 4. Độ phức tạp Big-O và sự khác biệt giữa `sorted()` và `list.sort()`

- **Big-O của `sort_shows`:** Python sử dụng thuật toán **Timsort**, có độ phức tạp thời gian:
  - Trường hợp xấu nhất và trung bình: **$O(n \log n)$**.
  - Trường hợp tốt nhất (gần như đã sắp xếp): **$O(n)$**.
  - Không gian phụ: **$O(n)$**.
  - Với $n = 20.000$ suất, việc sắp xếp 1 lần bằng `sorted()` mất chưa tới vài chục mili-giây (đáp ứng tốt yêu cầu dưới 2 giây).
- **`sorted()` vs `list.sort()`:**
  - `sorted(iterable, key=...)` **trả về một list mới** đã sắp xếp và giữ nguyên dữ liệu gốc (phù hợp yêu cầu không sửa lịch gốc).
  - `list.sort(key=...)` sắp xếp **tại chỗ (in-place)**, làm thay đổi trực tiếp list gốc và trả về `None`.
