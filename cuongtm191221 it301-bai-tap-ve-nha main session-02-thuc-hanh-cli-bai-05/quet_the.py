"""Nghiệp vụ nhật ký quẹt thẻ ra vào tòa nhà văn phòng Viettel Tower.

Mỗi lượt quẹt là một list: [mã thẻ, giờ quẹt tính bằng phút từ 00:00].
Nhật ký xếp theo thời gian, cũ trước mới sau.
"""

import timeit

SAMPLE_LOGS = [
    ["VT1024", 470],
    ["VT2048", 475],
    ["VT1024", 485],
    ["VT3001", 490],
    ["VT2048", 520],
    ["VT1024", 720],
    ["VT3001", 725],
    ["VT4096", 810],
]


def make_logs():
    """Có sẵn. Trả về bản sao nhật ký mẫu."""
    return [log[:] for log in SAMPLE_LOGS]


def make_big_logs(n):
    """Có sẵn. Nhật ký giả lập n lượt (xếp theo thời gian) dùng để đo hiệu năng."""
    return [[f"VT{1000 + k % 500}", k * 1440 // n] for k in range(n)]


def to_text(minute):
    """Có sẵn. 485 -> "08:05"."""
    return f"{minute // 60:02d}:{minute % 60:02d}"


def parse_time(text):
    """Đổi HH:MM thành số phút từ 00:00."""

    # Loại bỏ khoảng trắng thừa ở đầu và cuối.
    if isinstance(text, str):
        text = text.strip()

    if not isinstance(text, str) or len(text) != 5:
        raise ValueError("Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59")

    if text[2] != ":":
        raise ValueError("Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59")

    if not (text[:2].isdigit() and text[3:].isdigit()):
        raise ValueError("Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59")

    hour = int(text[:2])
    minute = int(text[3:])

    if not (0 <= hour <= 23 and 0 <= minute <= 59):
        raise ValueError("Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59")

    return hour * 60 + minute


def latest(logs, k):
    """Trả về k lượt gần nhất, mới nhất trước."""

    # Không chấp nhận bool dù bool là lớp con của int trong Python.
    if isinstance(k, bool) or not isinstance(k, int) or k <= 0:
        raise ValueError("Số lượt phải là số nguyên dương")

    # Cắt danh sách từ cuối về đầu.
    # logs không bị thay đổi vì slicing tạo ra list mới.
    return logs[-k:][::-1]


def add_swipe(logs, card, time_text):
    """Thêm lượt quẹt mới vào cuối nhật ký."""

    # Loại bỏ khoảng trắng ở hai đầu mã thẻ.
    if isinstance(card, str):
        card = card.strip()

    if (
        not isinstance(card, str)
        or len(card) != 6
        or card[:2].upper() != "VT"
        or not card[2:].isdigit()
    ):
        raise ValueError("Mã thẻ phải gồm VT và 4 chữ số")

    card = card.upper()

    minute = parse_time(time_text)

    if logs and minute < logs[-1][1]:
        previous_time = to_text(logs[-1][1])
        raise ValueError(f"Giờ quẹt không được sớm hơn lượt trước ({previous_time})")

    new_log = [card, minute]
    logs.append(new_log)

    return new_log


def count_card(logs, card):
    """Đếm số lượt quẹt của một thẻ."""

    # Kiểm tra định dạng mã thẻ.
    if (
        not isinstance(card, str)
        or len(card) != 6
        or card[:2].upper() != "VT"
        or not card[2:].isdigit()
    ):
        raise ValueError("Mã thẻ phải gồm VT và 4 chữ số")

    # Chuẩn hóa mã thẻ.
    card = card.upper()

    count = 0

    # Duyệt toàn bộ nhật ký để đếm số lần xuất hiện.
    for log in logs:
        if log[0].upper() == card:
            count += 1

    return count


def busiest_hour(logs):
    """Tìm giờ có nhiều lượt quẹt nhất."""

    # Tạo 24 bộ đếm tương ứng với 24 giờ trong ngày.
    # Bộ nhớ luôn cố định, không phụ thuộc số lượt quẹt.
    hour_counts = [0] * 24

    # Duyệt nhật ký và xác định giờ của từng lượt.
    for log in logs:
        hour = log[1] // 60
        hour_counts[hour] += 1

    # Nhật ký rỗng thì không có giờ đông nhất.
    if not logs:
        return None, 0

    # max tìm số lượt lớn nhất.
    max_count = max(hour_counts)

    # index trả về vị trí xuất hiện đầu tiên.
    # Vì duyệt từ 0 đến 23 nên khi bằng nhau sẽ lấy giờ sớm hơn.
    busiest = hour_counts.index(max_count)

    return busiest, max_count


def benchmark(sizes, number=10):
    """Đo thời gian trung bình một lần gọi hai thao tác tra cứu."""

    results = []

    for n in sizes:
        # Tạo nhật ký lớn để kiểm tra hiệu năng.
        logs = make_big_logs(n)

        # Đo tổng thời gian thực hiện count_card nhiều lần.
        count_time = timeit.timeit(lambda: count_card(logs, "VT1000"), number=number)

        # Đo tổng thời gian thực hiện busiest_hour nhiều lần.
        busiest_time = timeit.timeit(lambda: busiest_hour(logs), number=number)

        # Chia cho number để lấy thời gian trung bình một lần.
        # Nhân 1000 để đổi giây sang mili giây.
        count_ms = count_time / number * 1000
        busiest_ms = busiest_time / number * 1000

        results.append((n, count_ms, busiest_ms))

    return results
