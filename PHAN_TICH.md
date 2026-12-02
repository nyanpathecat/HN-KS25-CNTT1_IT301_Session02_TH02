# Phân tích và thiết kế: kho sách Fahasa

## 1. Input / Output

Kho là list các list con `[mã sách, tên sách, số cuốn tồn, giá bán (đồng)]`, giữ nguyên thứ tự nhập.

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 — Xem kho | không nhập | Mỗi đầu sách một dòng `1. FB001 \| Đắc Nhân Tâm \| tồn 12 \| 86.000đ`, rồi `Tổng: 5 đầu sách, 74 cuốn, trị giá 6.867.000đ` | Kho rỗng: `Kho sách đang trống.` |
| 2 — Nhập sách, mã đã có | mã (str), số lượng nhập thêm (str) | `Mã đã có: Mắt Biếc (tồn 4).` → `Đã cộng thêm sách. Tồn mới: 10.` | Số lượng `0`, `-2`, `2.5`, `abc`, rỗng: `Lỗi: Số lượng phải là số nguyên dương`, tồn giữ nguyên |
| 2 — Nhập sách, mã mới | mã, tên, giá bán, số lượng (str) | `Đã thêm sách mới FB006. Kho có 6 đầu sách.` | Mã trống: `Lỗi: Mã sách không được để trống`; mã đã có: `Lỗi: Mã sách FB001 đã có trong kho`; tên trống: `Lỗi: Tên sách không được để trống`; giá sai: `Lỗi: Giá bán phải là số nguyên dương`; số lượng sai: `Lỗi: Số lượng phải là số nguyên dương`. Kho giữ nguyên |
| 3 — Bán sách | mã (str), số lượng bán (str) | `Đã bán. Nhà Giả Kim còn 22 cuốn.`; bán đúng bằng tồn thì còn 0 cuốn | Mã không có: `Lỗi: Mã sách FB999 không có trong kho`; bán quá tồn: `Lỗi: Không đủ sách: còn 12 cuốn`; số lượng sai: `Lỗi: Số lượng phải là số nguyên dương`. Tồn giữ nguyên |
| 4 — Top 3 | không nhập | `Top 3 sách tồn nhiều nhất:` rồi tối đa 3 dòng có số thứ tự, tồn giảm dần, bằng tồn thì theo thứ tự kho | Kho rỗng: `Kho sách đang trống.`; kho ít hơn 3 đầu sách: in hết số đầu sách có |
| 5 — Thoát | không nhập | `Đã đóng sổ kho. Hẹn gặp lại!` và kết thúc chương trình | — |
| Menu | lựa chọn (str) | Gọi chức năng 1–5 tương ứng | Không thuộc 1–5 (kể cả rỗng, chữ): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi in lại menu và hỏi lại |

Mã sách được chuẩn hoá: bỏ khoảng trắng hai đầu và không phân biệt hoa thường (`fb005` tìm ra `FB005`). Mã mới được lưu ở dạng in hoa.

## 2. Luồng chương trình

```
main:
    books ← make_books()
    lặp mãi:
        show_menu()
        choice ← input("Chọn chức năng (1-5): ").strip()
        nếu choice = "1": show_books(books)
        nếu choice = "2": receive_menu(books)
        nếu choice = "3": sell_menu(books)
        nếu choice = "4": top_menu(books)
        nếu choice = "5": in lời tạm biệt; dừng
        ngược lại: in "Lựa chọn không hợp lệ, ..."
```

```
receive_menu(books):
    code ← input("Mã sách: ")
    nếu code rỗng: in "Lỗi: Mã sách không được để trống"; return
    book ← find_book(books, code)
    nếu book ≠ None:
        in "Mã đã có: <tên> (tồn <n>)."
        qty ← input("Số lượng nhập thêm: ")
        thử: n ← add_stock(book, qty)   # kiểm tra số nguyên dương rồi mới cộng
        lỗi ValueError: in "Lỗi: <thông báo>"; return
        in "Đã cộng thêm sách. Tồn mới: <n>."
    ngược lại:
        title ← input("Tên sách: "); price ← input("Giá bán (đồng): "); qty ← input("Số lượng nhập: ")
        thử: new ← add_book(books, code, title, price, qty)   # kiểm tra hết rồi mới append
        lỗi ValueError: in "Lỗi: <thông báo>"; return
        in "Đã thêm sách mới <mã>. Kho có <len(books)> đầu sách."
```

`sell_book` kiểm tra theo thứ tự: tìm mã → số lượng hợp lệ → đủ tồn → mới trừ kho. Mọi lỗi đều `raise ValueError` trước khi ghi, nên kho không bị lệch.

`add_book` kiểm tra theo thứ tự: mã trống → mã trùng → tên trống → giá → số lượng; chỉ `append` khi tất cả hợp lệ.

## 3. Top 3 và thứ tự của kho; bộ nhớ phụ

**Vì sao không sắp xếp thẳng trên kho:** `books` là danh sách có thứ tự nghiệp vụ (thứ tự nhập, dùng để phá hoà khi tồn bằng nhau và để hiển thị kho). Nếu gọi `books.sort(...)` thì thứ tự đó bị thay đổi vĩnh viễn: lần xem top sau sẽ phá hoà theo thứ tự đã sắp, và chức năng 1 in kho sai thứ tự. Vì vậy chỉ sắp xếp trên **bản sao**.

**Cách làm:** `ordered = sorted(books, key=lambda b: b[2], reverse=True)` rồi lấy `ordered[:k]`. `sorted` tạo list mới chứa **tham chiếu** tới các list con (không sao chép nội dung từng đầu sách), và sắp xếp ổn định nên các đầu sách bằng tồn giữ nguyên thứ tự trong kho kể cả khi `reverse=True`.

**Bộ nhớ phụ:** O(n) — thêm một list n tham chiếu (khoảng 8 byte mỗi phần tử trên bản 64-bit), không nhân bản dữ liệu sách. Bản thân kho và các list con không đổi. (Nếu chỉ cần k phần tử lớn nhất có thể dùng heap kích thước k: O(k), nhưng với k = 3 và n nhỏ thì `sorted` đơn giản, dễ đọc hơn.)

## 4. Big-O

| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
| 1 — Xem kho | O(n) | Duyệt n đầu sách để in và cộng dồn tổng (một lượt) |
| 2 — Nhập sách | O(n) | `find_book` quét tuyến tính n đầu sách; cộng tồn hoặc `append` là O(1) |
| 3 — Bán sách | O(n) | Tìm mã bằng quét tuyến tính; trừ tồn là O(1) |
| 4 — Top 3 | O(n log n) | `sorted` trên n phần tử; cắt `[:3]` là O(1). Không đổi thứ tự kho |
| 5 — Thoát | O(1) | Chỉ in thông báo và kết thúc |
| Menu | O(1) mỗi lượt (không tính chức năng được gọi) | So sánh chuỗi và rẽ nhánh |
