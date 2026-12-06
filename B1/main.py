"""Chương trình menu dòng lệnh thẻ thành viên Highlands Coffee. Chạy: python main.py"""
from tich_diem import make_bills, money, total_points, count_big, largest, add_bill, tier


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== HIGHLANDS COFFEE - THẺ THÀNH VIÊN =====")
    print("1. Xem lịch sử và điểm")
    print("2. Thêm hóa đơn")
    print("3. Đếm hóa đơn lớn")
    print("4. Hóa đơn lớn nhất")
    print("5. Thoát")


def show_history(bills):
    """Chức năng 1: mỗi hóa đơn một dòng có số thứ tự, rồi "Điểm: <p> - Hạng: <hạng>"; rỗng in "Chưa có hóa đơn nào."."""
    if not bills:
        print("Chưa có hóa đơn nào.")
        return
    for i, b in enumerate(bills, 1):
        print(f"{i}. {money(b)}")
    p = total_points(bills)
    print(f"Điểm: {p} - Hạng: {tier(p)}")


def count_menu(bills):
    """Chức năng 3: hỏi ngưỡng (số nguyên dương), in "Có <k> hóa đơn từ <ngưỡng> trở lên."."""
    s = input("Ngưỡng (đồng): ").strip()
    if not s.isdigit() or int(s) == 0:
        print("Lỗi: Ngưỡng phải là số nguyên dương")
        return
    t = int(s)
    print(f"Có {count_big(bills, t)} hóa đơn từ {money(t)} trở lên.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    bills = make_bills()
    while True:
        show_menu()
        c = input("Chọn chức năng (1-5): ").strip()
        if c == "1":
            show_history(bills)
        elif c == "2":
            try:
                amt = add_bill(bills, input("Số tiền hóa đơn (đồng): "))
                print(f"Đã thêm hóa đơn {money(amt)}. Điểm mới: {total_points(bills)}.")
            except ValueError as e:
                print(f"Lỗi: {e}")
        elif c == "3":
            count_menu(bills)
        elif c == "4":
            top = largest(bills)
            print("Chưa có hóa đơn nào." if top is None else f"Hóa đơn lớn nhất: {money(top)}")
        elif c == "5":
            print("Cảm ơn quý khách. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
