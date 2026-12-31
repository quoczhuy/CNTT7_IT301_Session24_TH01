# Phân tích và thiết kế: bảng test điểm thưởng Co.opmart

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem bảng test | Không có | `<k>. <số tiền> -> <điểm> điểm` và `Có <n> dòng test` | Bảng rỗng: `Có 0 dòng test` |
| 2. Thêm dòng test | `text` (`str`, dạng `"500000 100"`) | `Đã thêm dòng <k>: <số tiền> -> <điểm> điểm` | Thiếu/thừa phần: `Lỗi: Dòng test gồm số tiền và điểm mong đợi`; sai tiền: `Lỗi: Số tiền phải là số nguyên từ 0 đến 100000000`; sai điểm: `Lỗi: Điểm mong đợi phải là số nguyên từ 0 đến 20000`; trùng tiền: `Lỗi: Số tiền đã có trong bảng: <số tiền>` |
| 3. Chạy bản đang chạy | Không có | Từng dòng `ĐẠT`/`SAI` và `Bản đang chạy: <d>/<t> dòng đạt` | Có dòng sai: thêm `, dòng sai đầu tiên: <số tiền>` |
| 4. Chạy bản mới | Không có | Từng dòng `ĐẠT`/`SAI` và `Bản mới: <d>/<t> dòng đạt` | Hàm báo lỗi (vd `points_v2(0)`): ghi `thực tế lỗi ValueError \| SAI`, các dòng sau vẫn chạy |
| 5. Thoát | Không có | `Bảng có <n> dòng test. Tạm biệt!` và thoát | Nhập ngoài 1..5: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo `cases = make_cases()`, `amounts = {amount for amount, _ in cases}`.
2. Lặp vô hạn: in menu (`show_menu()`), đọc `choice`.
3. Rẽ nhánh theo `choice` (`"1"`..`"5"`), bọc trong `try ... except ValueError as err:` để in `Lỗi: {err}` mà không dừng chương trình.
4. Nếu `choice == "5"`, in lời chào và `break`.

## 3. Chạy tay hai bản

| Số tiền | `points_v1` | `points_v2` | Bản mới đúng yêu cầu? |
|---|---|---|---|
| 0đ | `0` | `ValueError` | **Sai** (yêu cầu hóa đơn 0đ được 0 điểm) |
| 9.999đ | `0` | `0` | Đúng |
| 10.000đ | `1` | `1` | Đúng |
| 499.999đ | `49` | `49` | Đúng |
| 500.000đ | `100` | `50` | **Sai** (nhầm `>= 500000` thành `> 500000`) |
| 500.001đ | `100` | `100` | Đúng |

## 4. Nhóm biên và dòng test

- **Số nhỏ nhất:** `0đ -> 0 điểm` (bắt lỗi `amount <= 0` của `points_v2`).
- **Ngay dưới mốc 10.000đ:** `9.999đ -> 0 điểm`.
- **Đúng mốc 10.000đ:** `10.000đ -> 1 điểm`.
- **Ngay dưới mốc 500.000đ:** `499.999đ -> 49 điểm`.
- **Đúng mốc 500.000đ:** `500.000đ -> 100 điểm` (bắt lỗi `>` thay vì `>=` của `points_v2`).
- **Ngay trên mốc 500.000đ:** `500.001đ -> 100 điểm`.

## 5. Vì sao bắt lỗi trong run_table; vì sao dùng tập amounts

- **Vì sao `run_table` phải bắt lỗi (`try ... except`):** Hàm đang được kiểm thử có thể ném ngoại lệ (như `points_v2(0)` ném `ValueError`). Nếu không bắt lỗi, cả công cụ kiểm thử sẽ dừng đột ngột và không chạy được các dòng test phía sau.
- **Vì sao dùng tập `amounts` (`set`):** Kiểm tra trùng số tiền trên `set` tốn $O(1)$ trung bình, nên 20.000 lần thêm và bảng 100.000 dòng chạy dưới 2 giây; nếu duyệt lại `cases` (`list`) sẽ tốn $O(n)$ mỗi lần thêm ($O(n^2)$ tổng).
