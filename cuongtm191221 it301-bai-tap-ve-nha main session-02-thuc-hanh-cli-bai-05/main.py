"""Chương trình menu dòng lệnh nhật ký quẹt thẻ Viettel Tower."""

from quet_the import (
    make_logs,
    to_text,
    latest,
    add_swipe,
    count_card,
    busiest_hour,
    benchmark,
)

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETTEL TOWER - NHẬT KÝ QUẸT THẺ =====")
    print("1. Xem các lượt quẹt gần nhất")
    print("2. Ghi lượt quẹt mới")
    print("3. Tra cứu")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def latest_menu(logs):
    """Chức năng 1: Xem các lượt quẹt gần nhất."""

    # Nhận số lượt muốn xem.
    k_text = input("Số lượt cần xem: ")

    try:
        # Chuyển dữ liệu nhập thành số nguyên.
        k = int(k_text)

        # Gọi hàm nghiệp vụ để lấy k lượt gần nhất.
        recent_logs = latest(logs, k)

        # Duyệt danh sách và in theo định dạng đề bài.
        for index, log in enumerate(recent_logs, start=1):
            card, minute = log

            print(f"{index}. {to_text(minute)} | {card}")

    except ValueError:
        print("Lỗi: Số lượt phải là số nguyên dương")


def add_menu(logs):
    """Chức năng 2: Ghi lượt quẹt mới."""

    card = input("Mã thẻ: ")
    time_text = input("Giờ quẹt (HH:MM): ")

    try:
        # Gọi hàm nghiệp vụ thêm lượt quẹt.
        new_log = add_swipe(logs, card, time_text)

        print(
            f"Đã ghi lượt {new_log[0]} lúc "
            f"{to_text(new_log[1])}. Tổng {len(logs)} lượt."
        )

    except ValueError as error:
        # In thông báo lỗi do hàm nghiệp vụ trả về.
        print(f"Lỗi: {error}")


def search_menu(logs):
    """Chức năng 3: Menu phụ tra cứu."""

    print("1. Số lượt của một thẻ  2. Giờ đông nhất")

    choice = input("Chọn tra cứu: ")

    if choice == "1":
        card = input("Mã thẻ: ")

        # Kiểm tra mã thẻ trước khi tra cứu.
        if len(card) != 6 or card[:2].upper() != "VT" or not card[2:].isdigit():
            print("Lỗi: Mã thẻ phải gồm VT và 4 chữ số")
            return

        # Gọi hàm đếm lượt của thẻ.
        total = count_card(logs, card)

        print(f"Thẻ {card.upper()} quẹt {total} lượt.")

    elif choice == "2":
        # Gọi hàm tìm giờ đông nhất.
        hour, total = busiest_hour(logs)

        if hour is None:
            print("Nhật ký chưa có lượt quẹt.")
        else:
            print(f"Giờ đông nhất: {hour:02d}:00-{hour:02d}:59 " f"với {total} lượt.")

    else:
        print("Lựa chọn không hợp lệ.")


def benchmark_menu():
    """Chức năng 4: Đo hiệu năng hai thao tác tra cứu."""

    # Gọi benchmark để lấy kết quả đo.
    results = benchmark(SIZES)

    print("n | đếm lượt một thẻ (ms) | giờ đông nhất (ms)")

    previous_count = None
    previous_busiest = None

    for n, count_ms, busiest_ms in results:

        # Dòng đầu tiên chưa có kết quả trước đó để so sánh.
        if previous_count is None:
            print(f"{n} | {count_ms:.2f} | {busiest_ms:.2f}")
        else:
            # Tính tỷ lệ thời gian so với kích thước trước.
            count_ratio = count_ms / previous_count if previous_count > 0 else 0

            busiest_ratio = busiest_ms / previous_busiest if previous_busiest > 0 else 0

            print(
                f"{n} | {count_ms:.2f} (x{count_ratio:.1f}) "
                f"| {busiest_ms:.2f} (x{busiest_ratio:.1f})"
            )

        # Cập nhật kết quả hiện tại để lần sau so sánh.
        previous_count = count_ms
        previous_busiest = busiest_ms


def main():
    """Vòng lặp menu chính."""

    # Lấy bản sao nhật ký mẫu.
    logs = make_logs()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ")

        if choice == "1":
            latest_menu(logs)

        elif choice == "2":
            add_menu(logs)

        elif choice == "3":
            search_menu(logs)

        elif choice == "4":
            benchmark_menu()

        elif choice == "5":
            print("Đã lưu nhật ký. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, " "vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
