"""Nghiệp vụ nút Quay lại, Tiến tới trên ứng dụng đọc báo VnExpress."""
from collections import deque

MAX_BACK = 5


class Reader:
    """Lưu bài đang đọc và hai danh sách lịch sử."""

    def __init__(self):
        self.current = "A100"
        self.back = deque(maxlen=MAX_BACK)
        self.forward = []


def check_code(text):
    """Chuẩn hóa và kiểm tra mã bài viết."""
    code = text.strip().upper()
    if len(code) != 4 or code[0] != "A" or not code[1:].isdigit():
        raise ValueError("Mã bài phải có dạng A và 3 chữ số")
    return code


def visit(reader, text):
    """Mở bài mới và xóa lịch sử tiến tới."""
    code = check_code(text)
    if code == reader.current:
        raise ValueError(f"Bạn đang đọc bài {reader.current}")

    reader.back.append(reader.current)
    reader.current = code
    reader.forward.clear()
    return reader.current


def go_back(reader):
    """Quay lại bài gần nhất; bài vừa rời đi được đẩy vào forward."""
    if not reader.back:
        raise ValueError("Không có bài để quay lại")

    reader.forward.append(reader.current)
    reader.current = reader.back.pop()
    return reader.current


def go_forward(reader):
    """Tiến tới bài vừa rời đi bằng thao tác Quay lại."""
    if not reader.forward:
        raise ValueError("Không có bài để tiến tới")

    reader.back.append(reader.current)
    reader.current = reader.forward.pop()
    return reader.current


def history(reader, which):
    """Trả về bản sao lịch sử theo thứ tự bài sẽ mở tiếp theo."""
    if which == "back":
        return list(reversed(reader.back))
    if which == "forward":
        return list(reversed(reader.forward))
    raise ValueError("Loại lịch sử không hợp lệ")
