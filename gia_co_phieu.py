"""Nghiệp vụ theo dõi giá đóng cửa một mã cổ phiếu trên ứng dụng SSI iBoard (dùng để học phân tích dữ liệu, không phải khuyến nghị đầu tư).

Giá đóng cửa các phiên lưu trong list số nguyên (đồng), phiên cũ trước, phiên mới sau; phiên đánh số từ 1.
"""
import sys
import timeit

SAMPLE = [97500, 98200, 96800, 95400, 99100, 101300, 100200, 102800, 101900, 103500]


def make_prices():
    """Có sẵn. Trả về bản sao giá 10 phiên mẫu của mã FPT."""
    return SAMPLE[:]


def make_big_prices(n):
    """Có sẵn. Giá giả lập n phiên."""
    return [50000 + (k * 7919) % 30000 for k in range(n)]


def money(amount):
    """Có sẵn. 103500 -> "103.500đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def add_price(prices, text):
    """Thêm giá phiên mới vào cuối, trả về số phiên. Giá phải là số nguyên từ 1.000 đến 10.000.000, sai báo
    ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000")."""
    if not isinstance(text, str):
        raise ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000")
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000")
    try:
        value = int(cleaned)
    except ValueError as err:
        raise ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000") from err
    # Từ chối chuỗi số thực dạng "1.5" hoặc ký tự khác số nguyên
    if str(value) != cleaned and not (cleaned.startswith("+") and cleaned[1:].isdigit()):
        raise ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000")
    if value < 1000 or value > 10000000:
        raise ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000")
    prices.append(value)
    return len(prices)


def recent_average(prices, k):
    """(list k giá gần nhất theo thứ tự phiên, giá trung bình làm tròn xuống); k lớn hơn số phiên thì lấy tất cả; rỗng trả ([], None)."""
    if not prices or k <= 0:
        return [], None
    count = len(prices) if k > len(prices) else k
    window = prices[-count:]
    avg = sum(window) // count
    return window, avg


def best_trade(prices):
    """Mua một lần rồi bán ở một phiên SAU đó: bộ (phiên mua, phiên bán, lãi) với lãi lớn nhất (phiên đánh số từ 1).
    Nhiều cách cùng lãi thì chọn phiên bán sớm nhất, rồi phiên mua sớm nhất. Không có cách nào lãi (> 0) trả None.
    Một lượt duyệt, bộ nhớ phụ O(1)."""
    if len(prices) < 2:
        return None

    # Một lượt duyệt O(n) với bộ nhớ phụ O(1): chỉ giữ giá thấp nhất từ đầu đến trước phiên hiện tại
    min_price = prices[0]
    min_idx = 0
    best_profit = 0
    best_buy = None
    best_sell = None

    for idx in range(1, len(prices)):
        current_price = prices[idx]
        profit = current_price - min_price
        # Dùng '>'strict để khi cùng lãi giữ phiên bán sớm nhất, và chỉ đổi min_price khi '<'strict để giữ phiên mua sớm nhất
        if profit > best_profit:
            best_profit = profit
            best_buy = min_idx + 1
            best_sell = idx + 1

        if current_price < min_price:
            min_price = current_price
            min_idx = idx

    if best_profit <= 0:
        return None
    return best_buy, best_sell, best_profit


def benchmark(sizes, number=5):
    """Với từng n trong sizes, trên make_big_prices(n): đo bằng timeit một lần best_trade (ms) và lấy sys.getsizeof của list giá.
    Trả về list bộ (n, ms, byte)."""
    results = []
    for n in sizes:
        series = make_big_prices(n)
        elapsed_ms = timeit.timeit(lambda: best_trade(series), number=number) * 1000.0 / number
        size_bytes = sys.getsizeof(series)
        results.append((n, elapsed_ms, size_bytes))
    return results