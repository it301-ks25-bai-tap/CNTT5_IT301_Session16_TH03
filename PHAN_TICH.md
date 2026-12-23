# Phân tích và thiết kế: Hệ thống lịch suất chiếu Galaxy Cinema

## 1. Input / Output và các bẫy dữ liệu

| Chức năng / Hàm | Đầu vào (thường & bẫy) | Đầu ra / Thông báo |
|---|---|---|
| **`check_time(text)`** | Thường: `" 08:00 "`, `"23:59"` | `"08:00"`, `"23:59"` |
| | Bẫy 3 (giờ sai): `"07:59"`, `"24:00"`, `"9:15"`, `"09:60"`, `"09-15"`, chữ | `ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")` |
| **1. `sort_shows(shows, mode)`** | `mode="gio"` (giờ tăng dần) hoặc `"ghe"` (ghế giảm dần) | `(list mới đã xếp, số lượt)`; không sửa `shows` gốc (Bẫy 5) |
| **2. `add_show`** | Thường: `("s6", "Thám tử Kiên", "16:20", "80")` | Thêm suất `S6`, trả `"S6"` |
| | Mã trống/trùng, tên phim trống, ghế ngoài `[0, 200]` | `ValueError` đúng thông báo đặc tả |
| **3. `book`** | Thường: `("s3", "5")` | Trừ ghế, trả số ghế còn lại (`0`) |
| | Bẫy 4: đặt `0` hoặc `11` vé, đặt quá ghế còn, mã không có | `ValueError` đúng thông báo, không đổi số ghế |

## 2. Hàm so sánh & Giải thuật Bubble sort có cờ

- **Hàm "suất `a` đứng trước suất `b`":**
  - `mode == "gio"`: `(a.gio, a.ma) < (b.gio, b.ma)` (giờ nhỏ trước, cùng giờ mã nhỏ trước).
  - `mode == "ghe"`: `(-a.ghe, a.ma) < (-b.ghe, b.ma)` (ghế nhiều trước, cùng ghế mã nhỏ trước — Bẫy 1: `S1` trước `S5`).
- **Bubble sort có cờ dừng sớm:**
  1. Tạo bản sao `rows = [s[:] for s in shows]`, đặt `passes = 0`.
  2. Mỗi lượt `i` từ `0` đến `n - 1`: đặt `swapped = False`, tăng `passes += 1`.
  3. Duyệt `j` từ `0` đến `n - 2 - i`: nếu `key(rows[j]) > key(rows[j + 1])` thì hoán đổi và đặt `swapped = True`.
  4. Hết lượt nếu `swapped == False` thì `break` (dừng sớm).

## 3. Chạy tay xếp theo giờ (`mode="gio"`) trên 5 suất mẫu

Ban đầu: `[S1(19:30), S2(09:15), S3(14:00), S4(10:45), S5(21:50)]`

- **Lượt 1:** `S1` đổi với `S2`, `S3`, `S4` $\rightarrow$ `[S2(09:15), S3(14:00), S4(10:45), S1(19:30), S5(21:50)]`, `swapped = True`.
- **Lượt 2:** `S3(14:00)` đổi với `S4(10:45)` $\rightarrow$ `[S2(09:15), S4(10:45), S3(14:00), S1(19:30), S5(21:50)]`, `swapped = True`.
- **Lượt 3:** Không có cặp nào đổi chỗ $\rightarrow$ `swapped = False` $\rightarrow$ dừng (`passes = 3`).
- **Vì sao lượt cuối không đổi chỗ vẫn phải chạy?** Vì thuật toán chỉ biết danh sách đã hoàn toàn có thứ tự sau khi đi hết một lượt mà không phát sinh bất kỳ lần hoán đổi nào (`swapped == False`).
