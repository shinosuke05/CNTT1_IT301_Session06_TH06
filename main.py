"""Chương trình menu dòng lệnh theo dõi giá cổ phiếu SSI. Chạy: python main.py"""
from gia_co_phieu import make_prices, money, add_price, recent_average, best_trade, benchmark

SIZES = (50000, 100000, 200000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SSI IBOARD - THEO DÕI GIÁ FPT =====")
    print("1. Thêm giá phiên mới")
    print("2. Xem k phiên gần nhất")
    print("3. Thời điểm mua bán tốt nhất trong quá khứ")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def _parse_positive_int(text):
    """Đọc số nguyên dương từ chuỗi nhập; sai báo ValueError."""
    cleaned = text.strip()
    if not cleaned.isdigit() or int(cleaned) <= 0:
        raise ValueError("Số phiên phải là số nguyên dương")
    return int(cleaned)


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    prices = make_prices()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            raw_price = input("Giá đóng cửa (đồng): ").strip()
            try:
                session_count = add_price(prices, raw_price)
            except ValueError as err:
                print(f"Lỗi: {err}")
            else:
                print(f"Đã thêm phiên {session_count}.")
        elif choice == "2":
            raw_k = input("Số phiên: ").strip()
            try:
                k = _parse_positive_int(raw_k)
            except ValueError as err:
                print(f"Lỗi: {err}")
            else:
                recent, avg = recent_average(prices, k)
                if not recent or avg is None:
                    print("Chưa có dữ liệu phiên.")
                else:
                    print(", ".join(money(p) for p in recent))
                    print(f"Trung bình {len(recent)} phiên: {money(avg)}")
        elif choice == "3":
            trade = best_trade(prices)
            if trade is None:
                print("Không có cách mua bán nào có lãi.")
            else:
                buy_session, sell_session, profit = trade
                print(f"Mua phiên {buy_session}, bán phiên {sell_session}: lãi {money(profit)} mỗi cổ phiếu.")
        elif choice == "4":
            rows = benchmark(SIZES, number=1)
            print("n | best_trade (ms) | getsizeof list giá (byte)")
            prev_ms = None
            for n, ms, size_bytes in rows:
                if prev_ms is None or prev_ms == 0:
                    ms_col = f"{ms:.2f}"
                else:
                    ms_col = f"{ms:.2f} (x{ms / prev_ms:.1f})"
                print(f"{n} | {ms_col} | {size_bytes}")
                prev_ms = ms
        elif choice == "5":
            print("Lưu ý: số liệu chỉ để học, không phải khuyến nghị đầu tư. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
    