# Phân tích và thiết kế: lọc sản phẩm theo giá Nguyễn Kim

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| `make_catalog` | Không có | Danh sách sản phẩm đã sắp xếp theo giá và mã | Không có |
| `check_price` | Chuỗi giá | Số nguyên hợp lệ | Giá phải là số nguyên từ 0 đến 200000000 |
| `in_range` | Danh sách, giá thấp, giá cao (`list`, `int`, `int`) | Sản phẩm trong khoảng giá, tính cả hai đầu | Khoảng giá không hợp lệ |
| `below` | Danh sách, giá (`list`, `int`) | Sản phẩm có giá nhỏ hơn mức nhập | Không có |
| `at_least` | Danh sách, giá (`list`, `int`) | Sản phẩm có giá từ mức nhập trở lên | Không có |
| `suggest` | Danh sách, ngân sách (`list`, `int`) | Sản phẩm vừa túi tiền nhất và sản phẩm rẻ nhất vượt ngân sách | Không có |
| `add_product` | Danh sách, tập mã, giá, mã, tên | Thêm sản phẩm đúng vị trí và trả về sản phẩm cùng chỉ số | Giá không hợp lệ, mã sai định dạng, mã trùng, tên không hợp lệ |
| Menu chính | Lựa chọn từ 1 đến 5 | Xem danh mục, lọc giá, gợi ý ngân sách, thêm sản phẩm hoặc thoát | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5 |
| Menu lọc | Lựa chọn từ 1 đến 4 | Lọc trong khoảng, dưới mức giá, từ mức giá trở lên hoặc quay lại | Lỗi: Lựa chọn lọc phải từ 1 đến 4 |

## 2. Luồng chương trình và menu phụ

- Khởi tạo danh mục sản phẩm và tập mã sản phẩm
- Hiển thị menu chính và nhận lựa chọn
- Chọn chức năng lọc giá sẽ mở menu phụ
- Menu phụ thực hiện một lần lọc rồi quay về menu chính
- Chức năng gợi ý tìm sản phẩm phù hợp với ngân sách
- Chức năng thêm sản phẩm kiểm tra dữ liệu, tìm vị trí và chèn vào danh mục
- Chọn thoát để kết thúc chương trình

## 3. Mốc tìm cho bisect; bảng vị trí trên dữ liệu mẫu

Sử dụng `bisect_left` để tìm vị trí đầu tiên có giá lớn hơn hoặc bằng mức cần tìm

| Giá tìm | Vị trí |
|---|---:|
| 2.490.000 | 0 |
| 3.990.000 | 1 |
| 4.000.000 | 3 |
| 8.990.000 | 4 |
| 9.000.000 | 6 |
| 12.990.000 | 6 |
| 30.000.000 | 8 |

## 4. Mốc "giá đến + 1"

- Muốn lấy sản phẩm có giá nhỏ hơn hoặc bằng giá đến
- Dùng `bisect_left(catalog, (high + 1,))` để tìm vị trí đầu tiên có giá lớn hơn giá đến
- Lấy dữ liệu từ vị trí bắt đầu đến vị trí kết thúc bằng lát cắt
- Cách này lấy đủ sản phẩm trùng giá ở hai đầu khoảng

## 5. Big-O

| Chức năng | Độ phức tạp |
|---|---|
| `in_range` | O(log n) tìm vị trí, O(1) tạo đối tượng khoảng |
| `below` | O(log n + k) |
| `at_least` | O(log n + k) |
| `suggest` | O(log n) |
| `add_product` | O(n) do chèn phần tử vào danh sách |
| `CatalogRange` | O(1) lấy độ dài, O(k) khi duyệt dữ liệu |

Trong đó `n` là số sản phẩm trong danh mục, `k` là số sản phẩm được lấy ra