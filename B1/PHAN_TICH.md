# Phân tích và thiết kế: thẻ thành viên Highlands

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Không nhập | Từng hóa đơn kèm STT, cuối bảng in điểm và hạng thẻ | List rỗng: `Chưa có hóa đơn nào.`; dưới 10.000đ được 0 điểm |
| 2 | Số tiền (`int`, 1.000–5.000.000) | Thêm cuối list, in tiền vừa thêm và điểm mới | Chữ, lẻ, rỗng, ngoài 1.000–5.000.000: giữ nguyên list, in `Lỗi: ...` |
| 3 | Ngưỡng (`int > 0`) | Số hóa đơn `>= ngưỡng` | List rỗng đếm ra 0; ngưỡng `<= 0`/chữ/lẻ: `Lỗi: Ngưỡng phải là số nguyên dương` |
| 4 | Không nhập | Hóa đơn lớn nhất | List rỗng (`None`): `Chưa có hóa đơn nào.` |
| Menu | Số 1-5 (`str`) | Chạy mục 1-4 rồi lặp lại; chọn 5 chào và dừng | Nhập sai: báo không hợp lệ và hỏi lại |

## 2. Luồng chương trình

1. Gán `bills = make_bills()`, lặp `while True` hiện menu và đọc `choice`.
2. Chọn `1`: gọi `show_history(bills)` in danh sách, điểm (`total_points`) và hạng (`tier`).
3. Chọn `2`: nhập tiền, gọi `add_bill` trong `try...except ValueError` để thêm hoặc in lỗi.
4. Chọn `3`: gọi `count_menu(bills)` kiểm tra ngưỡng dương rồi in `count_big`.
5. Chọn `4`: in `largest(bills)` (nếu `None` báo chưa có hóa đơn); chọn `5` chào và `break`.

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| total_points | `len == 0` -> `0` | `(bills[0] // 10000) + total_points(bills[1:])` | Mỗi bước `bills[1:]` giảm độ dài đi 1 nên về 0 |
| count_big | `len == 0` -> `0` | `(1 nếu >= threshold else 0) + count_big(bills[1:], threshold)` | Độ dài giảm 1 sau mỗi lần gọi nên về 0 |
| largest | `len == 0` -> `None`, `len == 1` -> `bills[0]` | So sánh `bills[0]` với `largest(bills[1:])`, trả số lớn hơn | Từ 2 phần tử mỗi bước giảm 1 nên chạm `len == 1` |

Chuỗi lời gọi của total_points([45000, 120000, 59000]):
`total_points([45000, 120000, 59000]) = 4 + total_points([120000, 59000]) = 4 + 12 + total_points([59000]) = 4 + 12 + 5 + total_points([]) = 4 + 12 + 5 + 0 = 21`

## 4. Hội viên có 5.000 hóa đơn

Chương trình bị dừng và báo `RecursionError`, vì 5.000 lần gọi đệ quy tạo hơn 5.000 tầng trên call stack trong khi Python mặc định chỉ cho khoảng 1.000 tầng.
