
"""Lọc sản phẩm theo giá Nguyễn Kim bằng bisect"""

from bisect import bisect_left


class CatalogRange:
    """Danh sách dạng lát cắt, không sao chép dữ liệu"""

    def __init__(self, catalog, start, end):
        self.catalog = catalog
        self.start = start
        self.end = end

    def __len__(self):
        return self.end - self.start

    def __iter__(self):
        for index in range(self.start, self.end):
            yield self.catalog[index]

    def __getitem__(self, index):
        if isinstance(index, slice):
            start, stop, step = index.indices(len(self))
            return [
                self.catalog[self.start + i]
                for i in range(start, stop, step)
            ]

        if index < 0:
            index += len(self)

        if index < 0 or index >= len(self):
            raise IndexError("Danh sách ngoài phạm vi")

        return self.catalog[self.start + index]

    def __eq__(self, other):
        if len(self) != len(other):
            return False

        return all(a == b for a, b in zip(self, other))


def make_catalog():
    """Dữ liệu mẫu đã được sắp xếp theo giá và mã"""
    return [
        (2490000, "NK1007", "Nồi chiên không dầu"),
        (3990000, "NK1002", "Máy lọc không khí"),
        (3990000, "NK1005", "Lò vi sóng"),
        (6490000, "NK1001", "Máy giặt 8kg"),
        (8990000, "NK1004", "Tủ lạnh 300L"),
        (8990000, "NK1008", "Điều hòa 1HP"),
        (12990000, "NK1003", "Tivi 55 inch"),
        (24990000, "NK1006", "Laptop văn phòng")
    ]


def money(value):
    """Đổi số thành chuỗi tiền Việt"""
    return "{:,}".format(value).replace(",", ".") + "đ"


def check_price(text):
    """Kiểm tra giá và chuyển thành số nguyên"""
    t = text.strip().replace(".", "")

    if not t.isdigit() or int(t) > 200000000:
        raise ValueError("Giá phải là số nguyên từ 0 đến 200000000")

    return int(t)


def in_range(catalog, low, high):
    """Lấy sản phẩm có giá trong khoảng"""
    if low > high:
        raise ValueError(
            "Khoảng giá không hợp lệ: %s - %s"
            % (money(low), money(high))
        )

    start = bisect_left(catalog, (low,))
    end = bisect_left(catalog, (high + 1,))

    return CatalogRange(catalog, start, end)


def below(catalog, price):
    """Lấy sản phẩm có giá nhỏ hơn price"""
    end = bisect_left(catalog, (price,))

    return catalog[:end]


def at_least(catalog, price):
    """Lấy sản phẩm có giá từ price trở lên"""
    start = bisect_left(catalog, (price,))

    return catalog[start:]


def suggest(catalog, budget):
    """Tìm sản phẩm phù hợp với ngân sách"""
    index = bisect_left(catalog, (budget + 1,))

    affordable = catalog[index - 1] if index > 0 else None
    over_budget = catalog[index] if index < len(catalog) else None

    return affordable, over_budget


def add_product(catalog, codes, price_text, code, name):
    """Thêm sản phẩm đúng vị trí theo giá và mã"""
    price = check_price(price_text)

    code = code.strip().upper()
    name = name.strip()

    if len(code) != 6 or not code.startswith("NK") or not code[2:].isdigit():
        raise ValueError("Mã sản phẩm phải có dạng NK và 4 chữ số")

    if code in codes:
        raise ValueError("Mã sản phẩm đã có: %s" % code)

    if not 1 <= len(name) <= 40:
        raise ValueError("Tên sản phẩm phải có từ 1 đến 40 ký tự")

    product = (price, code, name)
    index = bisect_left(catalog, (price, code, ""))

    catalog.insert(index, product)
    codes.add(code)

    return product, index
