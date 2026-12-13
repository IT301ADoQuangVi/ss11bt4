# Phân tích và thiết kế: VnExpress Back Forward CLI

## 1. Mô hình dữ liệu

`Reader` có ba trạng thái:

- `current`: mã bài đang đọc, khởi tạo là `A100`.
- `back`: `deque(maxlen=5)`, chứa các bài có thể quay lại. Bài gần nhất nằm ở cuối deque.
- `forward`: list dùng như ngăn xếp, chứa các bài có thể tiến tới. Bài sẽ mở tiếp nằm ở cuối list.

Mã bài được chuẩn hóa thành chữ hoa và phải có dạng `A` theo sau bởi đúng ba chữ số. Ví dụ `a201` trở thành `A201`.

## 2. Input/Output từng chức năng

| Chức năng | Input | Xử lý | Output |
|---|---|---|---|
| Xem bài đang đọc | Chọn `1` | Đọc `current`, không sửa trạng thái | `Đang đọc: <mã>` |
| Mở bài | Chọn `2`, nhập mã | Kiểm tra mã; từ chối nếu trùng `current`; append `current` vào `back`, cập nhật `current`, xóa `forward` | `Đang đọc: <mã mới>` hoặc `Lỗi: ...` |
| Quay lại | Chọn `3` | Nếu `back` có dữ liệu, đưa `current` vào `forward`, lấy cuối `back` làm `current` | `Đang đọc: <mã trước>`; nếu rỗng báo `Không có bài để quay lại` |
| Tiến tới | Chọn `4` | Nếu `forward` có dữ liệu, đưa `current` vào `back`, pop cuối `forward` thành `current` | `Đang đọc: <mã tiếp>`; nếu rỗng báo `Không có bài để tiến tới` |
| Xem lịch sử | Chọn `5`, chọn `1` hoặc `2` | Trả về bản sao theo thứ tự thao tác tiếp theo; không thay đổi hai cấu trúc gốc | Danh sách mã, ngăn cách bằng dấu phẩy; rỗng in `(trống)` |
| Thoát | Chọn `6` | Kết thúc vòng lặp | `Cảm ơn bạn đã đọc VnExpress!` |

Các lỗi nhập liệu: mã không hợp lệ báo `Mã bài phải có dạng A và 3 chữ số`; mở đúng bài hiện tại báo `Bạn đang đọc bài <mã>`; lựa chọn menu phụ sai báo `Lựa chọn không hợp lệ.`; lựa chọn menu chính sai báo `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.`. Các lỗi nghiệp vụ được bắt và in ra, chương trình tiếp tục chạy.

## 3. Luồng xử lý

1. Tạo `Reader` với `current = A100`, `back` rỗng và `forward` rỗng.
2. In menu chính, nhận lựa chọn.
3. Thực hiện đúng chức năng tương ứng. Chức năng mở bài nhận mã từ bàn phím, chuẩn hóa/kiểm tra trước khi thay đổi trạng thái.
4. Với lịch sử, nhận lựa chọn loại danh sách, hiển thị danh sách hoặc `(trống)`; không sửa dữ liệu.
5. Bắt `ValueError` tại vòng lặp menu để báo lỗi và quay lại menu.
6. Chỉ kết thúc khi người dùng chọn `6`.

Mã giả cho các thao tác chính:

```text
visit(code):
    chuẩn hóa và kiểm tra code
    nếu code == current: báo lỗi
    back.append(current)
    current = code
    forward.clear()

go_back():
    nếu back rỗng: báo lỗi
    forward.append(current)
    current = back.pop()

go_forward():
    nếu forward rỗng: báo lỗi
    back.append(current)
    current = forward.pop()
```

## 4. Minh họa trạng thái

Ký hiệu deque `back` được ghi từ trái sang phải theo thứ tự cũ đến mới; đỉnh của `forward` nằm bên phải.

| Thao tác | `current` | `back` | `forward` |
|---|---|---|---|
| Khởi tạo | A100 | [] | [] |
| Mở A201 | A201 | [A100] | [] |
| Mở A202 | A202 | [A100, A201] | [] |
| Thử mở A202 lần nữa | A202 | [A100, A201] | [] |
| Quay lại | A201 | [A100] | [A202] |
| Quay lại | A100 | [] | [A202, A201] |
| Xem lịch sử tiến tới | A100 | [] | [A202, A201] |
| Tiến tới | A201 | [A100] | [A202] |
| Mở A305 | A305 | [A100, A201] | [] |

Lần mở A202 trùng bài hiện tại không làm thay đổi bất kỳ trạng thái nào. Sau khi quay lại rồi mở A305, toàn bộ `forward` bị xóa, vì nhánh lịch sử cũ không còn là đường tiến tới hợp lệ.

## 5. Giới hạn 5 bài và thứ tự

Khi `back` đã có đủ 5 phần tử mà gọi `append(current)`, `deque(maxlen=5)` tự loại phần tử ở đầu deque (bài cũ nhất), sau đó giữ lại phần tử vừa thêm ở cuối. Vì vậy bài vừa đọc luôn được đưa vào lịch sử và không cần tự xóa thủ công.

`back` lưu bài gần nhất ở cuối nên Quay lại dùng `pop()` để lấy đúng bài đó. `forward` cũng dùng `append()` và `pop()` như stack LIFO: bài vừa rời đi gần nhất sẽ được tiến tới trước. Khi hiển thị lịch sử, dùng bản sao đảo ngược để bài sẽ đến trước đứng đầu; không đảo trực tiếp cấu trúc gốc.

## 6. Vì sao không xóa đầu list và độ phức tạp

Xóa `list[0]` hoặc `pop(0)` cần dịch chuyển các phần tử còn lại sang trái, tốn O(n). Nếu tự quản lý giới hạn bằng list, còn phải tự tính đúng thời điểm và vị trí xóa, dễ xóa nhầm phần tử mới hoặc làm sai thứ tự. `deque(maxlen=5)` tự giới hạn kích thước và tự loại phần tử cũ nhất khi append lúc đầy.

| Thao tác | Cấu trúc | Big-O |
|---|---|---|
| `back.append()` / tự loại phần tử đầu khi đầy | deque | O(1) |
| `back.pop()` | deque | O(1) |
| `forward.append()` / `forward.pop()` | list cuối | O(1) trung bình |
| `forward.clear()` | list | O(n) theo số phần tử cần giải phóng |
| Xem lịch sử, tạo bản sao đảo ngược | list | O(n) |
| Kiểm tra và chuẩn hóa mã bài | chuỗi độ dài cố định 4 | O(1) |
| Xem bài hiện tại | đọc thuộc tính | O(1) |

Do `back` tối đa 5 phần tử nên bộ nhớ lịch sử quay lại là O(1) theo giới hạn cố định; `forward` có thể tăng theo số lần quay lại và dùng O(n) bộ nhớ.
