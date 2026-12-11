
"""Chương trình menu dòng lệnh danh sách Xem tiếp FPT Play. Chạy: python main.py"""
from xem_tiep import make_list, watch, finish, next_show


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== FPT PLAY - XEM TIẾP =====")
    print("1. Xem danh sách")
    print("2. Mở một chương trình")
    print("3. Xem tiếp")
    print("4. Đánh dấu đã xem xong")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in Lỗi: <thông báo>."""
    danh_sach = make_list()

    while True:
        show_menu()
        chon = input("Chọn chức năng (1-5): ").strip()

        try:
            if chon == "1":
                print(danh_sach.to_text())
                print(f"Có {danh_sach.size} chương trình")

            elif chon == "2":
                ten = input("Tên chương trình: ").strip()
                ket_qua = watch(danh_sach, ten)
                print(ket_qua)

            elif chon == "3":
                chuong_trinh = next_show(danh_sach)
                print(chuong_trinh)

            elif chon == "4":
                ten = input("Tên chương trình: ").strip()
                ket_qua = finish(danh_sach, ten)
                print(ket_qua)

            elif chon == "5":
                print("Thoát chương trình.")
                break

            else:
                print("Lỗi: Vui lòng chọn chức năng từ 1 đến 5.")

        except ValueError as e:
            print(f"Lỗi: {e}")


if __name__ == "__main__":
    main()
