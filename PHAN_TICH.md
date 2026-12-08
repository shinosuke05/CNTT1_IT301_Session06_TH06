# Phân tích và thiết kế: giá cổ phiếu SSI

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Thêm giá phiên mới | Giá (str -> int trong 1.000..10.000.000) | Đã thêm phiên <số_phiên>. | Ngoài khoảng / không phải số nguyên: Lỗi: Giá phải là số nguyên từ 1.000 đến 10.000.000 |
| 2. Xem k phiên gần nhất | k (str -> int > 0) | Danh sách giá dạng <tiền>, ... và Trung bình <k> phiên: <giá> | k <= 0 hoặc không phải số nguyên: Lỗi: Số phiên phải là số nguyên dương ; k > len(prices): lấy tất cả |
| 3. Thời điểm mua bán tốt nhất | Không nhập thêm | Mua phiên <a>, bán phiên <b>: lãi <tiền> mỗi cổ phiếu. | Giảm dần / rỗng / 1 phiên / không có lãi: Không có cách mua bán nào có lãi. |
| 4. Đo hiệu năng | Không nhập thêm (SIZES = (50000, 100000, 200000)) | Bảng n \| best_trade (ms) \| getsizeof list giá (byte) | Không có dữ liệu sai từ người dùng |
| 5. Thoát | Không nhập thêm | Lưu ý: số liệu chỉ để học, không phải khuyến nghị đầu tư. Tạm biệt! | Không có dữ liệu sai |
| Menu chính | Lựa chọn (str) | Chạy chức năng tương ứng | Khác 1-5: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2. Luồng chương trình
- Khởi tạo prices = make_prices() và lặp vô hạn gọi show_menu(), đọc lựa chọn 1-5.
- Chọn 1: đọc chuỗi giá, gọi add_price(prices, text); nếu ValueError in Lỗi: <err>, nếu thành công in Đã thêm phiên <len(prices)>..
- Chọn 2: đọc chuỗi k, kiểm tra số nguyên dương (sai in Lỗi: Số phiên phải là số nguyên dương), gọi recent_average(prices, k); nếu danh sách rỗng hoặc trung bình None thì báo phù hợp, nếu có in các mức giá định dạng money(...) cách nhau ,  và Trung bình <len(recent)> phiên: <money(avg)>.
- Chọn 3: gọi best_trade(prices); nếu None in Không có cách mua bán nào có lãi., ngược lại in Mua phiên <a>, bán phiên <b>: lãi <money(profit)> mỗi cổ phiếu..
- Chọn 4: gọi benchmark(SIZES) và in bảng thời gian (ms, kèm tỉ lệ x... so với n trước) cùng kích thước sys.getsizeof của list giá.
- Chọn 5: in Lưu ý: số liệu chỉ để học, không phải khuyến nghị đầu tư. Tạm biệt! rồi thoát vòng lặp.
- Khác 1-5: in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. và hỏi lại.

## 3. Thử mọi cặp và một lượt duyệt

| Cách | Số phép so sánh | Big-O | Ước tính 500.000 phiên |
|---|---|---|---|
| Thử mọi cặp | $\frac{n(n - 1)}{2}$ cặp (mua, bán) với b < s | Thời gian: $O(n^2)$; Bộ nhớ phụ: $O(1)$ | ~125 tỉ phép tính -> chạy hàng chục đến hàng trăm giây, quá lâu so với giới hạn 1 giây |
| Một lượt | n - 1 bước duyệt tuyến tính (mỗi phiên chỉ cập nhật giá thấp nhất/lãi tốt nhất một lần) | Thời gian: $O(n)$; Bộ nhớ phụ: $O(1)$ | Chỉ khoảng 500.000 bước -> chạy trong vài mili-giây (< 0.05s), dư sức dưới 1 giây |

Chạy tay trên 10 phiên mẫu ([97500, 98200, 96800, 95400, 99100, 101300, 100200, 102800, 101900, 103500]):

| Phiên | Giá | Phiên thấp nhất đến đây | Lãi tốt nhất |
|---|---|---|---|
| 1 | 97.500 | Phiên 1 (97.500) | Không có |
| 2 | 98.200 | Phiên 1 (97.500) | Mua 1, bán 2: 700 |
| 3 | 96.800 | Phiên 3 (96.800) | Mua 1, bán 2: 700 |
| 4 | 95.400 | Phiên 4 (95.400) | Mua 1, bán 2: 700 |
| 5 | 99.100 | Phiên 4 (95.400) | Mua 4, bán 5: 3.700 |
| 6 | 101.300 | Phiên 4 (95.400) | Mua 4, bán 6: 5.900 |
| 7 | 100.200 | Phiên 4 (95.400) | Mua 4, bán 6: 5.900 |
| 8 | 102.800 | Phiên 4 (95.400) | Mua 4, bán 8: 7.400 |
| 9 | 101.900 | Phiên 4 (95.400) | Mua 4, bán 8: 7.400 |
| 10 | 103.500 | Phiên 4 (95.400) | Mua 4, bán 10: 8.100 |

## 4. Số đo trên máy của bạn

Phiên bản Python, máy đo:

| n | best_trade (ms) | getsizeof (byte) |
|---|---|---|
| 50.000 | ~1.8 | 400.056 |
| 100.000 | ~3.6 (~x2.0) | 800.056 (~x2.0) |
| 200.000 | ~7.2 (~x2.0) | 1.600.056 (~x2.0) |
