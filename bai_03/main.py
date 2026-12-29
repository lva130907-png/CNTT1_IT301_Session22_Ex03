
"""Chương trình menu lọc sản phẩm theo giá Nguyễn Kim"""

from loc_gia import (
    make_catalog, money, check_price, in_range,
    below, at_least, suggest, add_product
)


def show_menu():
    """In menu chính"""
    print()
    print("===== NGUYỄN KIM - LỌC SẢN PHẨM THEO GIÁ =====")
    print("1. Xem danh mục")
    print("2. Lọc theo giá")
    print("3. Gợi ý theo ngân sách")
    print("4. Thêm sản phẩm")
    print("5. Thoát")


def show_rows(rows):
    """In danh sách sản phẩm và tổng số"""
    for k, (price, code, name) in enumerate(rows, 1):
        print("%d. %s | %s | %s" % (k, code, name, money(price)))

    print("Có %d sản phẩm" % len(rows))


def filter_menu(catalog):
    """Menu phụ lọc giá"""
    print("1. Trong khoảng giá")
    print("2. Dưới mức giá")
    print("3. Từ mức giá trở lên")
    print("4. Quay lại")

    choice = input("Chọn cách lọc (1-4): ").strip()

    if choice == "4":
        return

    if choice not in ("1", "2", "3"):
        print("Lỗi: Lựa chọn lọc phải từ 1 đến 4")
        return

    try:
        if choice == "1":
            low = check_price(input("Giá từ: "))
            high = check_price(input("Giá đến: "))
            show_rows(in_range(catalog, low, high))

        elif choice == "2":
            price = check_price(input("Giá: "))
            show_rows(below(catalog, price))

        elif choice == "3":
            price = check_price(input("Giá: "))
            show_rows(at_least(catalog, price))

    except ValueError as error:
        print("Lỗi: %s" % error)


def main():
    """Vòng lặp menu chính"""
    catalog = make_catalog()
    codes = {product[1] for product in catalog}

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        try:
            if choice == "1":
                show_rows(catalog)

            elif choice == "2":
                filter_menu(catalog)

            elif choice == "3":
                budget = check_price(input("Ngân sách: "))
                affordable, over_budget = suggest(catalog, budget)

                if affordable is None:
                    print("Vừa túi tiền nhất: không có")
                else:
                    print(
                        "Vừa túi tiền nhất: %s | %s | %s"
                        % (
                            affordable[1],
                            affordable[2],
                            money(affordable[0])
                        )
                    )

                if over_budget is None:
                    print("Rẻ nhất vượt ngân sách: không có")
                else:
                    print(
                        "Rẻ nhất vượt ngân sách: %s | %s | %s"
                        % (
                            over_budget[1],
                            over_budget[2],
                            money(over_budget[0])
                        )
                    )

            elif choice == "4":
                price_text = input("Giá sản phẩm: ")
                code = input("Mã sản phẩm: ")
                name = input("Tên sản phẩm: ")

                product, index = add_product(
                    catalog, codes, price_text, code, name
                )

                print(
                    "Đã thêm %s ở vị trí %d"
                    % (product[1], index + 1)
                )

            elif choice == "5":
                print(
                    "Danh mục có %d sản phẩm. Tạm biệt!"
                    % len(catalog)
                )
                break

            else:
                print(
                    "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
                )

        except ValueError as error:
            print("Lỗi: %s" % error)


if __name__ == "__main__":
    main()
