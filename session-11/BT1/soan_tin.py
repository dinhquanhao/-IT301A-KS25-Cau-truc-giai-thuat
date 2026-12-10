"""Nghiệp vụ soạn tin nhắn với hai ngăn xếp Undo và Redo."""


class ArrayStack:
    """Ngăn xếp cài bằng list _items: đỉnh là phần tử cuối list."""

    def __init__(self):
        self._items = []

    def push(self, value):
        self._items.append(value)

    def pop(self):
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)


class Draft:
    """Có sẵn. Tin nhắn nháp: words, ngăn xếp hoàn tác undo_stack, ngăn xếp làm lại redo_stack."""

    def __init__(self):
        self.words = []
        self.undo_stack = ArrayStack()
        self.redo_stack = ArrayStack()

    def text(self):
        """Có sẵn. Nội dung tin nhắn, \"(trống)\" nếu chưa có từ nào."""
        return " ".join(self.words) if self.words else "(trống)"


def type_word(draft, text):
    """Thêm từ hợp lệ và ghi nhận thao tác mới."""
    word = text.strip()
    if not 1 <= len(word) <= 20 or any(char.isspace() for char in word):
        raise ValueError("Mỗi lần gõ một từ, 1 đến 20 ký tự")
    draft.words.append(word)
    draft.undo_stack.push(("gõ", word))
    # Thao tác mới mở một nhánh lịch sử mới.
    draft.redo_stack = ArrayStack()
    return word


def delete_word(draft):
    """Xóa từ cuối và lưu từ đã xóa để có thể phục hồi."""
    if not draft.words:
        raise ValueError("Tin nhắn đang trống")
    word = draft.words.pop()
    draft.undo_stack.push(("xóa", word))
    draft.redo_stack = ArrayStack()
    return word


def undo(draft):
    """Đảo ngược thao tác gần nhất, chuyển nó sang Redo."""
    if draft.undo_stack.is_empty():
        raise ValueError("Không có thao tác để hoàn tác")
    action = draft.undo_stack.pop()
    kind, word = action
    if kind == "gõ":
        draft.words.pop()
    else:
        draft.words.append(word)
    draft.redo_stack.push(action)
    return action


def redo(draft):
    """Thực hiện lại thao tác vừa hoàn tác, chuyển nó về Undo."""
    if draft.redo_stack.is_empty():
        raise ValueError("Không có thao tác để làm lại")
    action = draft.redo_stack.pop()
    kind, word = action
    if kind == "gõ":
        draft.words.append(word)
    else:
        draft.words.pop()
    # Không gọi type_word/delete_word ở đây: chúng sẽ xóa lịch sử Redo.
    draft.undo_stack.push(action)
    return action
