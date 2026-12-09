# Phân tích và thiết kế: lịch sử xem Galaxy Play

Quy ước: n là số mục hiện có (`size`), tối đa 6. `head` là mục cũ nhất, `tail` là mục vừa xem.

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Menu chính | Lựa chọn (chuỗi, 1-5) | Chạy chức năng tương ứng | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` (nhập `x`, `0`, `6`, để trống) |
| 1. Xem lịch sử (menu phụ) | Thứ tự (chuỗi, 1 hoặc 2) | Thứ tự 1: `to_text_backward()` (mới nhất trước), thứ tự 2: `to_text()` (cũ nhất trước), rồi dòng `<n> mục` | Menu phụ sai: `Lựa chọn không hợp lệ.` Lịch sử trống vẫn xem được: `None` và `0 mục` |
| 2. Xem một phim | Tên phim (chuỗi) | `Đã ghi <tên> vào lịch sử.` Nếu đang đủ 6 mục, in thêm `Đã bỏ mục cũ nhất: <tên mục bị bỏ>.` | Tên trống hoặc chỉ có khoảng trắng, hoặc dài hơn 40 ký tự: `Lỗi: Tên phim phải có từ 1 đến 40 ký tự` (tên được bỏ khoảng trắng hai đầu trước khi đếm) |
| 3. Xóa mục vừa xem | Không | `Đã xóa <tên> khỏi lịch sử.` | Lịch sử trống: `Lỗi: Lịch sử xem đang trống` (ở tầng danh sách là `IndexError("danh sách rỗng, không có phần tử để xóa")`, tầng nghiệp vụ kiểm tra `size` trước nên báo lỗi của đề) |
| 4. Nhập mục cũ | Tên phim (chuỗi) | `Đã nhập <tên> vào đầu lịch sử.` | Kiểm tra tên trước: `Lỗi: Tên phim phải có từ 1 đến 40 ký tự`; rồi mới kiểm tra đủ 6 mục: `Lỗi: Lịch sử đã đủ 6 mục, không nhập thêm mục cũ` |
| 5. Thoát | Không | `Hẹn gặp lại trên Galaxy Play!` rồi dừng | Không có |

Mọi lỗi dữ liệu đều được `main.py` bắt (`ValueError`), in `Lỗi: <thông báo>` rồi quay lại menu, chương trình không dừng.

## 2. Luồng chương trình

```
make_history() -> history
lặp mãi:
    in menu chính; đọc lựa chọn (bỏ khoảng trắng hai đầu)
    thử:
        nếu lựa chọn = 1: đọc thứ tự
            = 1: in to_text_backward() và "<size> mục"
            = 2: in to_text() và "<size> mục"
            khác: in "Lựa chọn không hợp lệ."
        nếu = 2: đọc tên; watch(); in "Đã ghi ..."; nếu có mục bị bỏ thì in "Đã bỏ mục cũ nhất: ..."
        nếu = 3: undo_last(); in "Đã xóa ... khỏi lịch sử."
        nếu = 4: đọc tên; import_old(); in "Đã nhập ... vào đầu lịch sử."
        nếu = 5: in lời tạm biệt; thoát vòng lặp
        khác: in thông báo menu chính sai
    bắt ValueError: in "Lỗi: " + thông báo
```

Mã giả các hàm nghiệp vụ:

```
watch(history, text):
    title = check_title(text)          # sai thì dừng ngay, chưa đổi gì
    add_last(title)
    nếu size > 6: dropped = remove_first()   # bỏ mục cũ nhất
    trả về (title, dropped)

undo_last(history):
    nếu size = 0: báo ValueError("Lịch sử xem đang trống")
    trả về remove_last()

import_old(history, text):
    title = check_title(text)          # kiểm tra tên trước
    nếu size >= 6: báo ValueError("Lịch sử đã đủ 6 mục, ...")
    add_first(title)
```

Các phương thức ở hai đầu không có vòng lặp: có `head`, `tail` và `size` nên chỉ gán vài con trỏ rồi tăng hoặc giảm `size`.

## 3. Sơ đồ prev, next, head, tail

Ký hiệu: `<->` là hai con trỏ `next` (sang phải) và `prev` (sang trái); `None` là không có node.

**remove_first, khi có 3 node (A, B, C)**

```
Trước:  head -> A <-> B <-> C <- tail         (A.prev = None, C.next = None)
Bước 1: removed = A
Bước 2: head = A.next        (head -> B)
Bước 3: B.prev = None        (B không còn trỏ ngược về A)
Bước 4: size = size - 1
Sau:    head -> B <-> C <- tail               (size 2, tail không đổi)
```

**remove_last, khi có 3 node (A, B, C)**

```
Trước:  head -> A <-> B <-> C <- tail
Bước 1: removed = C
Bước 2: tail = C.prev        (tail -> B)
Bước 3: B.next = None        (B không còn trỏ tới C)
Bước 4: size = size - 1
Sau:    head -> A <-> B <- tail               (size 2, head không đổi)
```

**remove_first, khi có 1 node (A)**

```
Trước:  head -> A <- tail                     (A.prev = None, A.next = None)
Bước 1: removed = A
Bước 2: head = A.next        (head = None)
Bước 3: head là None nên không có node nào để sửa prev; phải đặt tail = None
Bước 4: size = 0
Sau:    head = None, tail = None, size = 0
```

**remove_last, khi có 1 node (A)**

```
Trước:  head -> A <- tail
Bước 1: removed = A
Bước 2: tail = A.prev        (tail = None)
Bước 3: tail là None nên không có node nào để sửa next; phải đặt head = None
Bước 4: size = 0
Sau:    head = None, tail = None, size = 0
```

Bẫy hay gặp: quên đặt `tail = None` (hoặc `head = None`) khi xóa node duy nhất thì danh sách rỗng nhưng một đầu vẫn trỏ vào node đã xóa; lần thêm sau sẽ nối vào node ma. Nếu quên `B.prev = None` thì `head.prev` vẫn trỏ node đã xóa, đi ngược sẽ ra sai.

## 4. So sánh danh sách đơn và danh sách đôi

Danh sách đơn ở đây có `head` và `tail` (nếu chỉ có `head` thì `add_last` cũng là O(n)).

| Thao tác | Danh sách đơn (head, tail) | Danh sách đôi (head, tail, prev) |
|---|---|---|
| `add_first` | O(1) | O(1) |
| `add_last` | O(1) nhờ `tail` | O(1) |
| `remove_first` | O(1) | O(1) |
| `remove_last` | O(n): phải đi từ head tới node đứng trước tail để cắt `next` (có `tail` cũng không lùi được) | O(1): `tail = tail.prev` |
| In mới nhất trước | O(n) thời gian nhưng phải đảo: lưu tạm n phần tử hoặc đệ quy, tốn thêm O(n) bộ nhớ | O(n) thời gian, đi ngược theo `prev`, thêm O(1) bộ nhớ (ngoài chuỗi kết quả) |
| In cũ nhất trước | O(n) | O(n) |

Bộ nhớ thêm mỗi node: danh sách đơn có 1 con trỏ (`next`), danh sách đôi có 2 con trỏ (`prev`, `next`), tức thêm 1 con trỏ mỗi node (khoảng 8 byte trên máy 64 bit). Cả hai đều dùng thêm vài biến cho `head`, `tail`; danh sách đôi có thêm `size` để biết số mục ngay mà không phải đếm (O(1) thay vì O(n)).

Kết luận: với lịch sử xem, việc xóa mục vừa xem (`remove_last`) và in mới nhất trước đều chạm vào đầu cuối nên danh sách đôi đáng đổi thêm một con trỏ mỗi node. Giới hạn chỉ 6 mục nên chênh lệch bộ nhớ rất nhỏ.
