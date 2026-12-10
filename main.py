"""Chương trình menu dòng lệnh lệnh chuyển tiền chờ Agribank. Chạy: python main.py"""
from lenh_cho import make_line, money, submit, pending_total, process, bench_drain, memory_per_item

SIZES = (10000, 20000, 40000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AGRIBANK - LỆNH CHUYỂN TIỀN CHỜ XỬ LÝ =====")
    print("1. Xem lệnh chờ")
    print("2. Nhập lệnh")
    print("3. Xử lý lệnh")
    print("4. Đo so sánh với list")
    print("5. Thoát")


def main():
    """Vòng lặp menu; lỗi dữ liệu được thông báo và quay lại menu."""
    line = make_line()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            current = line.head
            while current is not None:
                order_code, account, amount = current.value
                print(f"{order_code} | {account} | {money(amount)}")
                current = current.next
            print(f"Tổng: {line.size} lệnh, {money(pending_total(line))}")

        elif choice == "2":
            account_text = input("Tài khoản nhận: ")
            amount_text = input("Số tiền: ")
            try:
                order_code, account, amount = submit(line, account_text, amount_text)
                print(f"Đã nhập {order_code}: {money(amount)}. Còn {line.size} lệnh chờ.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            k_text = input("Số lệnh cần xử lý: ")
            try:
                processed_orders = process(line, k_text)
                for order_code, account, amount in processed_orders:
                    print(f"Đã xử lý {order_code}: {money(amount)}")
                print(f"Còn {line.size} lệnh chờ.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            print("n | pop(0) (ms) | remove_first (ms)")
            rows = bench_drain(SIZES)
            for n, list_ms, linked_ms in rows:
                print(f"{n} | {list_ms:.1f} | {linked_ms:.1f}")
            slot_bytes, node_bytes = memory_per_item()
            print(f"Bộ nhớ mỗi phần tử: list {slot_bytes:g} byte, node {node_bytes:g} byte")
            difference_kib = (node_bytes - slot_bytes) * SIZES[-1] / 1024
            print(f"Chênh lệch với {SIZES[-1]:,} lệnh: khoảng {difference_kib:.1f} KiB")

        elif choice == "5":
            print("Agribank cảm ơn quý khách!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
