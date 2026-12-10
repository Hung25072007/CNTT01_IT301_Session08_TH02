
# PHÂN TÍCH BÀI TẬP FPT PLAY - XEM TIẾP

## 1. Phân tích Input / Output

### Chức năng 1: Xem danh sách
- Input: Không có.
- Output: Danh sách chương trình từ head đến tail và số lượng chương trình.
- Danh sách rỗng: Hiển thị None và Có 0 chương trình.

### Chức năng 2: Mở một chương trình
- Input: Tên chương trình.
- Output: Đưa chương trình lên đầu danh sách.
- Nếu chương trình đã tồn tại: Chuyển node cũ lên đầu.
- Nếu chương trình đã ở đầu: Không thay đổi danh sách.
- Nếu chương trình chưa tồn tại: Tạo node mới ở đầu.
- Nếu vượt quá 5 chương trình: Xóa node cuối và thông báo tên chương trình bị xóa.
- Nếu tên trống hoặc dài hơn 40 ký tự: Thông báo lỗi.

### Chức năng 3: Xem tiếp
- Input: Không có.
- Output: Tên chương trình ở head.
- Nếu danh sách rỗng: Thông báo danh sách trống.

### Chức năng 4: Đánh dấu đã xem xong
- Input: Không có.
- Output: Xóa chương trình ở head.
- Nếu danh sách rỗng: Thông báo không có chương trình để xóa.

### Chức năng 5: Thoát
- Input: Lựa chọn 5.
- Output: Thông báo đã thoát và kết thúc chương trình.

## 2. Luồng chương trình

1. Khởi tạo danh sách bằng make_list().
2. Hiển thị menu.
3. Nhận lựa chọn từ người dùng.
4. Xử lý chức năng tương ứng.
5. Kiểm tra dữ liệu đầu vào.
6. Quay lại menu sau mỗi thao tác.
7. Chỉ kết thúc khi người dùng chọn 5.

## 3. Sơ đồ liên kết

### Trước khi mở lại chương trình ở cuối

head                                  tail
 |                                      |
 A -> B -> C -> D -> None

### Sau khi mở lại chương trình D

head                                  tail
 |                                      |
 D -> A -> B -> C -> None

Giải thích:
- Tìm node D và node đứng trước D là C.
- Cho C.next = None.
- Cập nhật tail = C.
- Cho D.next = head cũ.
- Cập nhật head = D.

### Khi mở chương trình thứ sáu

Trước khi thêm:

head                                  tail
 |                                      |
 A -> B -> C -> D -> E -> None

Thêm F vào đầu:

head                                       tail
 |                                           |
 F -> A -> B -> C -> D -> E -> None

Xóa node cuối E:

head                                  tail
 |                                      |
 F -> A -> B -> C -> D -> None

Kết quả: Danh sách còn 5 chương trình.

## 4. Bảng trường hợp biên của add_first

| Trường hợp | Xử lý | Kết quả |
|---|---|---|
| Danh sách rỗng | Gán head và tail bằng node mới | Một node |
| Một node | Node mới trỏ đến head cũ | Hai node |
| Nhiều node | Node mới trỏ đến head cũ | Thêm đầu |
| Đã đủ 5 node | Thêm đầu rồi xóa cuối | Còn tối đa 5 node |

## 5. Bảng trường hợp biên của remove

| Trường hợp | Xử lý | Kết quả |
|---|---|---|
| Danh sách rỗng | Không thực hiện | False |
| Một node | Đặt head và tail bằng None | Danh sách rỗng |
| Xóa head | Chuyển head sang node tiếp theo | Xóa đầu |
| Xóa tail | Node trước tail trỏ None, cập nhật tail | Xóa cuối |
| Xóa node giữa | Nối node trước với node sau | Xóa node cần tìm |
| Không có node cần xóa | Duyệt hết danh sách | False |

## 6. Độ phức tạp Big-O

Gọi n là số chương trình trong danh sách.

| Hàm | Độ phức tạp |
|---|---|
| add_first | O(1) |
| remove | O(n) |
| watch | O(n) |
| get_first | O(1) |
| remove_first | O(1) |
| count | O(1) |
| to_text | O(n) |

Giải thích watch:
- Cần duyệt danh sách để tìm chương trình.
- Nếu tìm thấy, chuyển node lên đầu trong O(1).
- Nếu không tìm thấy, thêm đầu trong O(1).
- Nếu vượt giới hạn, xóa cuối bằng remove() trong O(n).
- Vì vậy độ phức tạp tổng thể là O(n).

## 7. Kết luận

Chương trình sử dụng danh sách liên kết đơn với hai con trỏ head và tail.

Các thao tác thêm, xóa và chuyển chương trình đều cập nhật đúng liên kết.

Danh sách không vượt quá 5 chương trình, không có dữ liệu trùng và xử lý được các trường hợp danh sách rỗng, một node, xóa đầu, xóa cuối.
