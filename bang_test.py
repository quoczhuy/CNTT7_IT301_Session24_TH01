"""Bảng test cho hàm tính điểm thưởng của Co.opmart: chạy từng dòng (số tiền, điểm mong đợi) với một bản cài đặt và báo dòng sai."""


def make_cases():
    """Có sẵn. Bảng test ban đầu: list (số tiền hóa đơn, điểm mong đợi)."""
    return [(0, 0), (9999, 0), (10000, 1), (250000, 25), (499999, 49)]


def money(value):
    """Có sẵn. 500000 -> "500.000đ"."""
    return "{:,}".format(value).replace(",", ".") + "đ"


def points_v1(amount):
    """Có sẵn. Bản đang chạy (đúng): mỗi 10.000đ được 1 điểm; hóa đơn từ 500.000đ được nhân đôi."""
    points = amount // 10000
    if amount >= 500000:
        points *= 2
    return points


def points_v2(amount):
    """Có sẵn. Bản mới do nhóm khác viết lại, đang chờ kiểm thử."""
    if amount <= 0:
        raise ValueError("Số tiền phải lớn hơn 0")
    points = amount // 10000
    if amount > 500000:
        points *= 2
    return points


def parse_case(text):
    """text dạng "500000 100" (số tiền, điểm mong đợi; số tiền được viết dấu chấm): trả (số tiền, điểm). Số tiền từ 0 đến 100000000, điểm từ 0 đến 20000."""
    parts = text.strip().split()
    if len(parts) != 2:
        raise ValueError("Dòng test gồm số tiền và điểm mong đợi")
    raw_amount = parts[0].replace(".", "")
    if not raw_amount.isdigit() or not 0 <= int(raw_amount) <= 100000000:
        raise ValueError("Số tiền phải là số nguyên từ 0 đến 100000000")
    raw_points = parts[1]
    if not raw_points.isdigit() or not 0 <= int(raw_points) <= 20000:
        raise ValueError("Điểm mong đợi phải là số nguyên từ 0 đến 20000")
    return (int(raw_amount), int(raw_points))


def add_case(cases, amounts, text):
    """Thêm một dòng test vào cuối cases; amounts là tập số tiền đang có trong bảng (cập nhật luôn). Trả dòng đã thêm."""
    amount, expected = parse_case(text)
    if amount in amounts:
        raise ValueError(f"Số tiền đã có trong bảng: {money(amount)}")
    case = (amount, expected)
    cases.append(case)
    amounts.add(amount)
    return case


def run_table(func, cases):
    """Chạy func với từng dòng test: trả list (số tiền, mong đợi, thực tế, đạt hay không) theo thứ tự bảng. func báo lỗi thì thực tế là chuỗi "lỗi <tên lỗi>" và dòng đó không đạt; các dòng sau vẫn chạy."""
    results = []
    for amount, expected in cases:
        try:
            actual = func(amount)
            ok = (actual == expected)
        except Exception as err:
            actual = f"lỗi {type(err).__name__}"
            ok = False
        results.append((amount, expected, actual, ok))
    return results


def summary(results):
    """Trả (số dòng đạt, tổng số dòng, số tiền của dòng sai đầu tiên hoặc None)."""
    passed = sum(1 for _, _, _, ok in results if ok)
    total = len(results)
    first = next((amount for amount, _, _, ok in results if not ok), None)
    return (passed, total, first)
