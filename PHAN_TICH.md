# Phân tích và thiết kế: lệnh chờ Agribank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem lệnh chờ | Không có | In từng lệnh, tổng số lệnh và tổng tiền | Không có |
| Nhập lệnh | Tài khoản (str), số tiền (str) | Đã nhập LCxxxx, số tiền và số lệnh còn chờ | Tài khoản phải gồm 13 chữ số; số tiền không hợp lệ |
| Xử lý lệnh | Số lệnh cần xử lý (str) | In từng lệnh đã xử lý và số lệnh còn chờ | Số lệnh phải là số nguyên dương; không có lệnh chờ xử lý |
| Đo so sánh | Không có | In thời gian lấy phần tử và bộ nhớ mỗi phần tử | Không có |
| Thoát | Lựa chọn (str) | Agribank cảm ơn quý khách! | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2. Luồng chương trình

1. Khởi tạo danh sách liên kết với 4 lệnh mẫu.
2. Hiển thị menu chính và nhận lựa chọn.
3. Xử lý theo chức năng:
   - Xem lệnh: duyệt từ `head`, tính tổng số lệnh và tổng tiền.
   - Nhập lệnh: kiểm tra tài khoản, số tiền rồi thêm vào `tail`.
   - Xử lý lệnh: kiểm tra số lượng, lấy lần lượt từ `head`.
   - Đo: tạo dữ liệu trước, đo thời gian `pop(0)` và `remove_first`, sau đó đo bộ nhớ.
   - Thoát: in lời cảm ơn và kết thúc.
4. Nếu dữ liệu sai, in thông báo lỗi và quay lại menu.
5. Tiếp tục cho đến khi người dùng chọn thoát.

## 3. Thời gian

| Thao tác | list | Danh sách liên kết | Lý do |
|---|---|---|---|
| Lấy một phần tử ở đầu | O(n) | O(1) | List phải dịch chuyển phần tử; danh sách liên kết chỉ đổi `head`. |
| Lấy hết n phần tử | O(n²) | O(n) | List phải dịch chuyển nhiều lần; danh sách liên kết mỗi lần lấy chỉ cập nhật con trỏ. |

Phiên bản Python, máy đo: Python 3.13.5

| n | pop(0) (ms) | remove_first (ms) |
|---|---:|---:|
| 10.000 | 7,9 | 1,2 |
| 20.000 | 20,9 | 2,3 |
| 40.000 | 81,2 | 4,9 |

*Lưu ý: Thời gian có thể thay đổi tùy cấu hình máy và phiên bản Python.*

## 4. Bộ nhớ

- Một ô list: 8 byte.
- Một node: 136 byte.
- Node tốn bộ nhớ hơn vì ngoài giá trị còn phải lưu con trỏ `next` và thông tin đối tượng.
- Với 40.000 lệnh:

  Chênh lệch = (136 - 8) × 40.000 = 5.120.000 byte ≈ 5.000 KiB.

## 5. Kết luận

- List Python tiết kiệm bộ nhớ hơn và truy cập theo chỉ số nhanh.
- Danh sách liên kết đơn tốn bộ nhớ hơn nhưng thêm cuối và lấy đầu đều O(1).
- Với Agribank, xử lý lệnh theo FIFO và số lượng lệnh lớn, danh sách liên kết đơn phù hợp hơn vì tránh phải dịch chuyển hàng loạt phần tử khi xử lý lệnh chờ.
- Đổi lại, hệ thống cần chấp nhận chi phí bộ nhớ cao hơn.