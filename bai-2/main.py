
"""Chương trình menu dòng lệnh cho kho sách Fahasa. Chạy: python main.py"""
from kho_sach import make_books, money, format_book, stock_summary, find_book, add_stock, add_book, sell_book, top_stock


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== FAHASA NGUYỄN HUỆ - QUẢN LÝ KHO SÁCH =====")
    print("1. Xem kho sách")
    print("2. Nhập sách")
    print("3. Bán sách")
    print("4. Top 3 sách tồn nhiều nhất")
    print("5. Thoát")


def show_books(books):
    """Chức năng 1: mỗi đầu sách một dòng có số thứ tự, rồi dòng tổng; kho rỗng in "Kho sách đang trống."."""

    if len(books) == 0:
        print("Kho sách đang trống.")
        return
    
    for i in range(len(books)):
        print(f"{i + 1}. {format_book(books[i])}")

    total = stock_summary(books)
    print(f"Tổng: {total[0]} đầu sách, {total[1]} cuốn, trị giá {money(total[2])}")


def receive_menu(books):
    """Chức năng 2: hỏi mã; mã đã có thì chỉ hỏi số lượng nhập thêm, mã mới thì hỏi tên, giá, số lượng."""

    code = input("Mã sách: ").strip().upper()
    book = find_book(books, code)

    try:
        if book is not None:
            print(f"Mã đã có: {book[1]} (tồn {book[2]}).")
            quantity = input("Số lượng nhập thêm: ").strip()
            new_quantity = add_stock(book, quantity)
            print(f"Đã cộng thêm sách. Tồn mới: {new_quantity}.")
        else:
            title = input("Tên sách: ").strip().title()
            price = input("Giá bán (đồng): ").strip()
            quantity = input("Số lượng nhập: ").strip()

            new_book = add_book(books, code, title, price, quantity)
            print(f"Đã thêm sách mới {new_book[0]}. Kho có {len(books)} đầu sách.")

    except ValueError as e:
        print(f"Lỗi: {e}")


def sell_menu(books):
    """Chức năng 3: hỏi mã và số lượng bán; in kết quả hoặc "Lỗi: <thông báo>"."""

    code = input("Mã sách: ").strip()
    quantity = input("Số lượng bán: ").strip()
    try:
        book = sell_book(books, code, quantity)
        print(f"Đã bán. {book[1]} còn {book[2]} cuốn.")
    except ValueError as e:
        print(f"Lỗi: {e}")


def top_menu(books):
    """Chức năng 4: in "Top 3 sách tồn nhiều nhất:" và các dòng có số thứ tự; kho rỗng in "Kho sách đang trống."."""

    if len(books) == 0:
        print("Kho sách đang trống.")
        return

    print("Top 3 sách tồn nhiều nhất:")
    top_books = top_stock(books, 3)
    for i in range(len(top_books)):
        print(f"{i + 1}. {format_book(top_books[i])}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5, gọi chức năng tương ứng; lựa chọn sai in thông báo và hỏi lại."""

    books = make_books()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        match choice:
            case "1":
                show_books(books)
            case "2":
                receive_menu(books)
            case "3":
                sell_menu(books)
            case "4":
                top_menu(books)
            case "5":
                print("Đã đóng sổ kho. Hẹn gặp lại!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()