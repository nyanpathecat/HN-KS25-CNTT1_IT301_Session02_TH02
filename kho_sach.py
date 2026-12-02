"""Nghiệp vụ kho sách của nhà sách Fahasa chi nhánh Nguyễn Huệ.

Mỗi đầu sách là một list: [mã sách, tên sách, số cuốn tồn, giá bán (đồng)].
"""

SAMPLE_BOOKS = [
    ["FB001", "Đắc Nhân Tâm", 12, 86000],
    ["FB002", "Nhà Giả Kim", 25, 79000],
    ["FB003", "Tuổi Trẻ Đáng Giá Bao Nhiêu", 8, 90000],
    ["FB004", "Cây Cam Ngọt Của Tôi", 25, 108000],
    ["FB005", "Mắt Biếc", 4, 110000],
]


def make_books():
    """Có sẵn. Trả về bản sao kho sách mẫu."""
    return [book[:] for book in SAMPLE_BOOKS]


def money(amount):
    """Có sẵn. 1250000 -> "1.250.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def format_book(book):
    """Có sẵn. "FB001 | Đắc Nhân Tâm | tồn 12 | 86.000đ"."""
    return f"{book[0]} | {book[1]} | tồn {book[2]} | {money(book[3])}"


def parse_positive(text, message):
    """Có sẵn. Đổi chuỗi thành số nguyên dương; sai (rỗng, chữ, số thực, 0, âm) báo ValueError(message)."""
    text = text.strip()
    if not text.isdigit() or int(text) == 0:
        raise ValueError(message)
    return int(text)


def stock_summary(books):
    """Trả về bộ (số đầu sách, tổng số cuốn tồn, tổng giá trị tồn = tổng số cuốn × giá của từng đầu sách)."""
    # Duyệt một lượt, cộng dồn số đầu sách, số cuốn và trị giá từng đầu sách.
    total_titles = 0
    total_quantity = 0
    total_value = 0
    for book in books:
        total_titles += 1
        total_quantity += book[2]
        total_value += book[2] * book[3]
    return (total_titles, total_quantity, total_value)


def find_book(books, code):
    """Đầu sách có mã code (không phân biệt hoa thường, bỏ khoảng trắng hai đầu) hoặc None."""
    # Chuẩn hoá mã cần tìm rồi so sánh với mã từng đầu sách (cũng đã chuẩn hoá).
    wanted = code.strip().upper()
    for book in books:
        if book[0].strip().upper() == wanted:
            return book
    return None


def add_stock(book, qty_text):
    """Cộng thêm số cuốn vào đầu sách đã có, trả về số tồn mới.
    Số lượng sai báo ValueError("Số lượng phải là số nguyên dương")."""
    # Kiểm tra số lượng trước khi đụng vào tồn kho để lỗi không làm lệch sổ.
    qty = parse_positive(qty_text, "Số lượng phải là số nguyên dương")
    book[2] += qty
    return book[2]


def add_book(books, code, title, price_text, qty_text):
    """Thêm đầu sách mới vào cuối kho, trả về đầu sách mới. Lỗi (kho giữ nguyên):
    "Mã sách không được để trống", "Mã sách <MÃ> đã có trong kho", "Tên sách không được để trống",
    "Giá bán phải là số nguyên dương", "Số lượng phải là số nguyên dương"."""
    # Chuẩn hoá mã và tên; kiểm tra lần lượt từng trường, chỉ ghi vào kho khi mọi thứ hợp lệ.
    clean_code = code.strip().upper()
    clean_title = title.strip()
    if not clean_code:
        raise ValueError("Mã sách không được để trống")
    if find_book(books, clean_code) is not None:
        raise ValueError(f"Mã sách {clean_code} đã có trong kho")
    if not clean_title:
        raise ValueError("Tên sách không được để trống")
    price = parse_positive(price_text, "Giá bán phải là số nguyên dương")
    qty = parse_positive(qty_text, "Số lượng phải là số nguyên dương")

    # Đầu sách mới luôn nằm ở cuối kho.
    book = [clean_code, clean_title, qty, price]
    books.append(book)
    return book


def sell_book(books, code, qty_text):
    """Bán qty cuốn, trả về đầu sách sau khi bán. Lỗi (kho giữ nguyên): "Mã sách <MÃ> không có trong kho",
    "Số lượng phải là số nguyên dương", "Không đủ sách: còn <n> cuốn"."""
    # Tìm sách trước, sau đó kiểm tra số lượng và số tồn rồi mới trừ kho.
    book = find_book(books, code)
    if book is None:
        raise ValueError(f"Mã sách {code.strip().upper()} không có trong kho")
    qty = parse_positive(qty_text, "Số lượng phải là số nguyên dương")
    if qty > book[2]:
        raise ValueError(f"Không đủ sách: còn {book[2]} cuốn")
    book[2] -= qty
    return book


def top_stock(books, k):
    """List k đầu sách tồn nhiều nhất, nhiều trước; bằng nhau thì giữ thứ tự trong kho; không làm đổi thứ tự của books."""
    # Sắp xếp trên một bản sao (sorted trả về list mới) để kho giữ nguyên thứ tự.
    # Sắp xếp ổn định của Python giữ thứ tự trong kho khi số tồn bằng nhau.
    ordered = sorted(books, key=lambda book: book[2], reverse=True)
    return ordered[:k]
