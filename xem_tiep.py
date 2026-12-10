
"""Module quản lý danh sách Xem tiếp của FPT Play."""


class Node:
    """Node lưu tên một chương trình."""

    def __init__(self, data):
        self.data = data
        self.next = None


class ContinueList:
    """Danh sách liên kết đơn quản lý tối đa 5 chương trình."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0
        self.limit = 5

    def add_first(self, data):
        """Thêm một node vào đầu danh sách."""
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head = new_node

        self.size += 1

    def remove(self, data):
        """Xóa node có tên tương ứng."""
        if self.head is None:
            return False

        # Trường hợp xóa node đầu.
        if self.head.data == data:
            self.head = self.head.next
            self.size -= 1

            if self.head is None:
                self.tail = None

            return True

        # Tìm node đứng trước node cần xóa.
        current = self.head

        while current.next is not None:
            if current.next.data == data:
                deleted_node = current.next
                current.next = deleted_node.next

                # Nếu xóa node cuối thì cập nhật tail.
                if deleted_node == self.tail:
                    self.tail = current

                self.size -= 1
                return True

            current = current.next

        return False

    def watch(self, name):
        """Mở chương trình và đưa chương trình lên đầu."""
        current = self.head
        previous = None

        # Tìm chương trình đã có trong danh sách.
        while current is not None:
            if current.data == name:
                # Đã ở đầu thì không cần thay đổi.
                if current == self.head:
                    return None

                # Tách node khỏi vị trí hiện tại.
                previous.next = current.next

                # Nếu node ở cuối thì cập nhật tail.
                if current == self.tail:
                    self.tail = previous

                # Đưa node lên đầu.
                current.next = self.head
                self.head = current

                return None

            previous = current
            current = current.next

        # Chưa có thì thêm vào đầu.
        self.add_first(name)

        # Nếu vượt giới hạn thì xóa node cuối.
        if self.size > self.limit:
            old_name = self.tail.data
            self.remove(old_name)
            return old_name

        return None

    def to_text(self):
        """Chuyển danh sách thành chuỗi."""
        result = []
        current = self.head

        while current is not None:
            result.append(current.data)
            current = current.next

        if len(result) == 0:
            return "None"

        return " -> ".join(result) + " -> None"

    def count(self):
        """Trả về số chương trình."""
        return self.size

    def get_first(self):
        """Lấy chương trình ở đầu danh sách."""
        if self.head is None:
            return None

        return self.head.data

    def remove_first(self):
        """Xóa chương trình ở đầu danh sách."""
        if self.head is None:
            return None

        name = self.head.data
        self.head = self.head.next
        self.size -= 1

        if self.head is None:
            self.tail = None

        return name


def make_list():
    """Tạo danh sách mẫu gồm 4 chương trình."""
    continue_list = ContinueList()

    continue_list.add_first("Phim tối thứ Bảy")
    continue_list.add_first("Thời sự 19h")
    continue_list.add_first("V-League vòng 5")
    continue_list.add_first("Cà phê sáng")

    return continue_list
