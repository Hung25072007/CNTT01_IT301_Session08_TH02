
"""Quản lý danh sách Xem tiếp FPT Play."""


class Node:
    """Node lưu thông tin một chương trình."""

    def __init__(self, data):
        self.data = data
        self.next = None


class ContinueList:
    """Danh sách liên kết đơn quản lý chương trình xem tiếp."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def to_text(self):
        """Chuyển danh sách thành chuỗi."""
        result = ""
        current = self.head

        while current is not None:
            result += current.data + " -> "
            current = current.next

        return result + "None"

    def add_first(self, ten):
        """Thêm chương trình vào đầu danh sách."""
        node = Node(ten)

        if self.head is None:
            self.head = node
            self.tail = node
        else:
            node.next = self.head
            self.head = node

        self.size += 1

    def remove(self, ten):
        """Xóa chương trình theo tên."""
        current = self.head
        previous = None

        while current is not None:
            if current.data == ten:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next

                if current == self.tail:
                    self.tail = previous

                self.size -= 1

                if self.head is None:
                    self.tail = None

                return True

            previous = current
            current = current.next

        return False

    def contains(self, ten):
        """Kiểm tra chương trình đã tồn tại chưa."""
        current = self.head

        while current is not None:
            if current.data == ten:
                return True
            current = current.next

        return False


def make_list():
    """Tạo danh sách mẫu gồm 4 chương trình."""
    danh_sach = ContinueList()

    danh_sach.add_first("Phim tối thứ Bảy")
    danh_sach.add_first("Thời sự 19h")
    danh_sach.add_first("V-League vòng 5")
    danh_sach.add_first("Cà phê sáng")

    return danh_sach


def watch(danh_sach, ten):
    """Mở chương trình và đưa lên đầu danh sách."""
    ten = ten.strip()

    if ten == "":
        raise ValueError("Tên chương trình không được để trống.")

    if len(ten) > 40:
        raise ValueError("Tên chương trình không được dài quá 40 ký tự.")

    if danh_sach.head is not None and danh_sach.head.data == ten:
        return f"Đang xem: {ten}."

    if danh_sach.contains(ten):
        danh_sach.remove(ten)

    danh_sach.add_first(ten)

    if danh_sach.size > 5:
        ten_cu = danh_sach.tail.data
        danh_sach.remove(ten_cu)
        return (
            f"Đang xem: {ten}.\n"
            f"Đã bỏ chương trình cũ nhất: {ten_cu}."
        )

    return f"Đang xem: {ten}."


def next_show(danh_sach):
    """Lấy chương trình ở đầu danh sách."""
    if danh_sach.head is None:
        raise ValueError("Danh sách Xem tiếp đang trống.")

    return f"Xem tiếp: {danh_sach.head.data}."


def finish(danh_sach, ten):
    """Đánh dấu chương trình đã xem xong bằng cách xóa khỏi danh sách."""
    ten = ten.strip()

    if ten == "":
        raise ValueError("Tên chương trình không được để trống.")

    if not danh_sach.remove(ten):
        raise ValueError("Không tìm thấy chương trình.")

    return f"Đã đánh dấu xem xong: {ten}."
