"""Nghiệp vụ lệnh chuyển tiền chờ xử lý tại Agribank.

Lệnh là tuple (mã lệnh, số tài khoản nhận, số tiền). Lệnh được xử lý theo
thứ tự nhập: lấy ở head, nhập ở tail. Danh sách liên kết đơn có head, tail,
size; không dùng list Python để lưu danh sách lệnh.
"""
import sys
import timeit


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class OrderLine:
    """Danh sách liên kết đơn có head, tail, size; issued là số lệnh đã cấp mã."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0
        self.issued = 0

    def add_last(self, value):
        """Thêm value sau tail, tăng size."""
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1

    def remove_first(self):
        """Lấy và trả về giá trị ở head, giảm size; rỗng báo IndexError."""
        if self.head is None:
            raise IndexError("danh sách rỗng, không có phần tử để lấy")
        removed_value = self.head.value
        self.head = self.head.next
        self.size -= 1
        if self.head is None:
            self.tail = None
        return removed_value


def money(value):
    """Có sẵn. 2500000 -> "2.500.000đ"."""
    return f"{value:,}".replace(",", ".") + "đ"


def submit(line, account_text, amount_text):
    """Kiểm tra dữ liệu và thêm lệnh mới; trả về tuple lệnh vừa nhập."""
    account = str(account_text).strip()
    if len(account) != 13 or not account.isascii() or not account.isdigit():
        raise ValueError("Số tài khoản phải gồm 13 chữ số")

    amount_string = str(amount_text).strip()
    if not amount_string.isascii() or not amount_string.isdigit():
        raise ValueError("Số tiền phải là số nguyên từ 10.000 đến 500.000.000")
    amount = int(amount_string)
    if amount < 10000 or amount > 500000000:
        raise ValueError("Số tiền phải là số nguyên từ 10.000 đến 500.000.000")

    order_code = "LC" + str(line.issued + 1).zfill(4)
    order = (order_code, account, amount)
    line.add_last(order)
    line.issued += 1
    return order


def make_line():
    """Có sẵn. Danh sách mẫu 4 lệnh."""
    line = OrderLine()
    for account, amount in [("1500201234567", "2500000"), ("3100205551234", "15000000"),
                            ("1500209876543", "750000"), ("5400201112223", "120000000")]:
        submit(line, account, amount)
    return line


def pending_total(line):
    """Tổng số tiền các lệnh đang chờ, duyệt từ head."""
    total_amount = 0
    current = line.head
    while current is not None:
        total_amount += current.value[2]
        current = current.next
    return total_amount


def process(line, k_text):
    """Xử lý tối đa k lệnh theo thứ tự, trả về list lệnh đã xử lý."""
    k_string = str(k_text).strip()
    if not k_string.isascii() or not k_string.isdigit() or int(k_string) <= 0:
        raise ValueError("Số lệnh phải là số nguyên dương")
    if line.size == 0:
        raise ValueError("Không có lệnh chờ xử lý")

    amount_to_process = int(k_string)
    if amount_to_process > line.size:
        amount_to_process = line.size

    processed = []
    for _ in range(amount_to_process):
        processed.append(line.remove_first())
    return processed


def bench_drain(sizes, number=1):
    """Đo thời gian lấy hết dữ liệu; dựng dữ liệu nằm ngoài phần tính giờ."""
    if number < 1:
        number = 1
    rows = []
    for n in sizes:
        # Chuẩn bị các bản dữ liệu trước khi bấm giờ.
        list_batches = [list(range(n)) for _ in range(number)]
        linked_batches = []
        for _ in range(number):
            linked_line = OrderLine()
            for value in range(n):
                linked_line.add_last(value)
            linked_batches.append(linked_line)

        def drain_lists():
            for data in list_batches:
                while data:
                    data.pop(0)

        def drain_linked():
            for linked_line in linked_batches:
                while linked_line.size:
                    linked_line.remove_first()

        list_seconds = timeit.timeit(drain_lists, number=1) / number
        linked_seconds = timeit.timeit(drain_linked, number=1) / number
        rows.append((n, list_seconds * 1000, linked_seconds * 1000))
    return rows


def memory_per_item():
    """Byte mỗi phần tử theo công thức yêu cầu; không tính bộ nhớ giá trị."""
    slot_bytes = (sys.getsizeof([0] * 1000) - sys.getsizeof([])) / 1000
    sample = Node(0)
    node_bytes = sys.getsizeof(sample) + sys.getsizeof(sample.__dict__)
    return slot_bytes, node_bytes
