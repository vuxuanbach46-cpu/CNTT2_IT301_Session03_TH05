# Phân tích và thiết kế: nhật ký quẹt thẻ Viettel Tower

## 1. Input / Output |

## 2. Luồng chương trình

1. Chương trình khởi tạo nhật ký quẹt thẻ mẫu bằng `make_logs()`.
2. Hiển thị menu chính và yêu cầu người dùng nhập lựa chọn.
3. Nếu chọn 1:
   - Nhập số lượt `k`.
   - Kiểm tra `k` là số nguyên dương.
   - Lấy `k` lượt gần nhất bằng `latest()`.
   - Đảo thứ tự để hiển thị lượt mới nhất trước.
4. Nếu chọn 2:
   - Nhập mã thẻ và giờ quẹt.
   - Chuẩn hóa mã thẻ thành chữ in hoa và loại bỏ khoảng trắng thừa.
   - Kiểm tra định dạng mã thẻ và thời gian.
   - Kiểm tra thời gian mới không sớm hơn lượt quẹt cuối cùng.
   - Nếu hợp lệ, thêm lượt quẹt vào cuối nhật ký bằng `add_swipe()`.
   - Nếu không hợp lệ, in thông báo lỗi và giữ nguyên nhật ký.
5. Nếu chọn 3:
   - Hiển thị menu tra cứu phụ.
   - Chọn 1 để đếm số lượt quẹt của một mã thẻ bằng `count_card()`.
   - Chọn 2 để tìm giờ đông nhất bằng `busiest_hour()`.
6. Nếu chọn 4:
   - Tạo các nhật ký giả lập với 20.000, 40.000 và 80.000 lượt.
   - Dùng `timeit` đo thời gian thực hiện hai thao tác.
   - In kết quả và so sánh tỉ lệ thời gian giữa các kích thước dữ liệu.
7. Nếu chọn 5:
   - In `Đã lưu nhật ký. Tạm biệt!`.
   - Kết thúc chương trình.
8. Nếu nhập lựa chọn không hợp lệ, in thông báo lỗi và quay lại menu chính.

## 3. Big-O

| Thao tác        | Thời gian     | Bộ nhớ phụ | Lý do                                                                                     |
| --------------- | ------------- | ---------- | ----------------------------------------------------------------------------------------- |
| `parse_time`    | O(1)          | O(1)       | Chỉ kiểm tra và chuyển đổi một chuỗi thời gian có độ dài cố định.                         |
| `latest`        | O(k)          | O(k)       | Cắt và đảo danh sách để lấy tối đa k lượt gần nhất, không làm thay đổi nhật ký gốc.       |
| `add_swipe`     | O(1)          | O(1)       | Kiểm tra mã thẻ, thời gian và thêm một phần tử vào cuối danh sách.                        |
| `count_card`    | O(n)          | O(1)       | Duyệt toàn bộ nhật ký để đếm số lượt của mã thẻ cần tìm.                                  |
| `busiest_hour`  | O(n)          | O(1)       | Duyệt n lượt quẹt và sử dụng một danh sách cố định gồm 24 bộ đếm giờ.                     |
| `benchmark`     | O(n × number) | O(n)       | Mỗi kích thước dữ liệu tạo một nhật ký n phần tử; các phép đo được lặp lại theo `number`. |
| `make_big_logs` | O(n)          | O(n)       | Tạo danh sách gồm n lượt quẹt giả lập.                                                    |

Trong đó:

- `n` là tổng số lượt quẹt trong nhật ký.
- `k` là số lượt gần nhất cần xem.
- `number` là số lần lặp khi đo hiệu năng.

## 4. Số đo trên máy của bạn

Phiên bản Python, máy đo: Python 3.x, Windows 11, CPU Intel, RAM 16 GB.

| n      | Đếm lượt một thẻ (ms)          | Giờ đông nhất (ms)             |
| ------ | ------------------------------ | ------------------------------ |
| 20.000 | Điền theo kết quả chạy thực tế | Điền theo kết quả chạy thực tế |
| 40.000 | Điền theo kết quả chạy thực tế | Điền theo kết quả chạy thực tế |
| 80.000 | Điền theo kết quả chạy thực tế | Điền theo kết quả chạy thực tế |

**Nhận xét:**

- Khi số lượt quẹt tăng, thời gian thực hiện `count_card` và `busiest_hour` cũng tăng theo.
- Cả hai thao tác đều có độ phức tạp thời gian O(n) vì phải duyệt toàn bộ nhật ký.
- `count_card` chỉ sử dụng một biến đếm nên bộ nhớ phụ là O(1).
- `busiest_hour` sử dụng danh sách 24 bộ đếm cố định nên bộ nhớ phụ cũng là O(1), không tăng theo số lượt quẹt.
- Kết quả đo thực tế có thể chênh lệch do cấu hình máy và các tiến trình đang chạy.
