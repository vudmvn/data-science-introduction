# Giáo Trình Bài Giảng Tương Tác — Bài 3: Giới thiệu ngôn ngữ lập trình Python (Phần 2)
## Học phần: Khoa học Dữ liệu Cơ bản trong Kinh tế & Kinh doanh (FDA.6.1.2.01.V) — NEU

> **Giao diện bài giảng tương tác trực tuyến:** [`bai-3-bai-giang-tuong-tac.html`](./bai-3-bai-giang-tuong-tac.html)  
> **Tài liệu học tập nguồn:** `Bài 3_Giới thiệu ngôn ngữ lập trình Python_B2.pdf` (25 trang)  
> **Bộ đề trắc nghiệm tự chấm:** [`bai-3-quiz-tu-cham.md`](./bai-3-quiz-tu-cham.md) · [`bai-3-quiz-dap-an.md`](./bai-3-quiz-dap-an.md)  
> **Bộ 10 bài tập tự làm thực hành:** [`bai-3-bai-tap-tu-lam.md`](./bai-3-bai-tap-tu-lam.md) · [`bai-3-bai-tap-dap-an.md`](./bai-3-bai-tap-dap-an.md)  
> **Bối cảnh kinh doanh xuyên suốt:** Chuỗi cửa hàng cà phê giả định **NeuTech Coffee**

---

## 📌 Tổng quan lộ trình học tập tuần tự (10 mục học)
Mỗi mục học tương ứng với một khối kiến thức trọng tâm từ slide bài giảng Buổi 3 (`Bài 3_Giới thiệu ngôn ngữ lập trình Python_B2.pdf`). Người học cần vượt qua câu hỏi chốt chặn (Checkpoint) của từng mục để mở khóa mục tiếp theo.

| Mục | Tiêu đề chuyên đề | Trang PDF | Khái niệm cốt lõi | Số khối code |
| :---: | :--- | :---: | :--- | :---: |
| **01** | **Từ dữ liệu đơn lẻ đến quy trình tự động** | tr. 1–2 | Kết nối Buổi 2 → Buổi 3; 3 trụ cột điều khiển luồng & đóng gói hàm | 1 khối ví dụ |
| **02** | **Các phương thức xử lý chuỗi (`str`)** | tr. 4 | `lower()`, `upper()`, `strip()`, `replace()`, `split()`, `join()`, tính bất biến | 3 khối (2 ví dụ + 1 thực hành) |
| **03** | **Định dạng chuỗi với `f-string`** | tr. 5 | Chèn biến `{bien}`, biểu thức trong ngoặc nhọn, định dạng số báo cáo | 3 khối (2 ví dụ + 1 thực hành) |
| **04** | **Từ điển (`dict`) & Tra cứu khóa–giá trị** | tr. 6 | Cặp `key: value`, tra cứu, cập nhật, thêm khóa mới, `.get()`, `in` | 3 khối (2 ví dụ + 1 thực hành) |
| **05** | **Câu lệnh điều kiện `if / elif / else`** | tr. 7–8 | Rẽ nhánh theo điều kiện, dấu `:`, thụt lề, điều kiện một dòng (ternary) | 4 khối (3 ví dụ + 1 thực hành) |
| **06** | **Vòng lặp `for` & Duyệt dữ liệu** | tr. 11–12 | Iterable (`list`, `tuple`, `range`, `set`, `str`, `dict`), mẫu cộng dồn | 3 khối (2 ví dụ + 1 thực hành) |
| **07** | **Vòng lặp `while` & Điều kiện dừng** | tr. 13 | Lặp theo điều kiện, toán tử `-=`, phòng tránh vòng lặp vô hạn | 4 khối (3 ví dụ + 1 thực hành) |
| **08** | **Hàm (`def`) & Cơ chế `return`** | tr. 16–17 | Khai báo `def`, tham số vs. đối số, phân biệt `return` và `print()` | 3 khối (2 ví dụ + 1 thực hành) |
| **09** | **Tham số tùy chọn & Trả về nhiều giá trị** | tr. 18–19 | Giá trị mặc định `giam_gia=0`, trả về `tuple`, giải nén biến | 4 khối (3 ví dụ + 1 thực hành) |
| **10** | **Bài tập mẫu tổng hợp có lời giải** | tr. 9–10, 14–15, 20–21, 25 | Luyện tập 1, 2, 3 trong PDF và hệ thống tính hóa đơn ca bán hàng | 4 khối ví dụ |
| | **TỔNG CỘNG** | **25 trang** | **Hoàn chỉnh nền tảng Python lập trình ứng dụng kinh doanh** | **32 khối (24 ví dụ + 8 thực hành)** |

---

## MỤC 01/10: Từ dữ liệu đơn lẻ đến quy trình tự động
> 📖 **Tham chiếu bài giảng:** PDF tr. 1–2 · **Trọng tâm:** *Tổng quan Buổi 3: Kết nối biến & danh sách thành máy tính hóa đơn hoàn chỉnh cho NeuTech Coffee*

Ở Buổi 2, bạn đã làm quen với biến, số, chuỗi, logic, `list`, `tuple` và `set`. Tuy nhiên, để vận hành một quán cà phê thật sự — lưu bảng giá tra nhanh theo tên món, làm sạch tên khách nhập sai định dạng, tự động cộng tiền cho đơn hàng bất kỳ số ly, xét điều kiện giảm giá và đóng gói công thức tính tiền — chúng ta cần ba trụ cột của Buổi 3:

#### 🧭 BA TRỤ CỘT KIẾN THỨC BUỔI 3
- **PHẦN 3.1 · Chuỗi, Dict & Điều kiện:** Chuẩn hóa văn bản (lower, strip), định dạng f-string, tra cứu bảng giá bằng dict và rẽ nhánh if/elif/else.
- **PHẦN 3.2 · Vòng lặp for & while:** Tự động duyệt từng ly trong đơn hàng bằng for hoặc lặp theo điều kiện tồn kho với while.
- **PHẦN 3.3 · Hàm (def) trong Python:** Đóng gói quy trình tính hóa đơn tái sử dụng, tham số mặc định và trả về nhiều giá trị bằng tuple.

> **Liên hệ thực tế xuyên suốt (PDF tr. 2):** Mọi khái niệm trong buổi học được minh họa qua việc vận hành **NeuTech Coffee**: lưu thông tin món, làm sạch dữ liệu đầu vào, tính tiền đơn hàng nhiều ly, áp dụng ưu đãi cho khách và đóng gói quy trình thành hàm tái sử dụng.

### 1. Bước nhảy tư duy: Từ lưu trữ tĩnh (Buổi 2) sang tự động hóa quy trình (Buổi 3)

Nếu Buổi 2 cung cấp các "viên gạch dữ liệu" (số, chuỗi, `list`, `tuple`, `set`), thì Buổi 3 cung cấp "bộ não điều khiển" giúp chương trình tự đọc, tự làm sạch, tự quyết định và tự lặp lại trên hàng nghìn đơn hàng mà không cần con người thao tác tay.

| Bài toán vận hành NeuTech Coffee | Hạn chế nếu chỉ dùng kiến thức Buổi 2 | Giải pháp nâng cấp ở Buổi 3 |
| :--- | :--- | :--- |
| Khách nhập tên lộn xộn (" an ", "TRÀ ĐÀO") | Không đồng nhất, tra bảng giá dễ bị lệch hoa/thường. | Chuẩn hóa bằng strip(), lower(), replace(). |
| Tra cứu giá bán của 50 món | Phải nhớ vị trí chỉ số [0], [1],... rất dễ nhầm lẫn. | Lưu bảng giá bằng dict để tra trực tiếp theo tên món. |
| Áp dụng khuyến mãi nhiều bậc | Chỉ tạo được giá trị True/False chứ chưa rẽ nhánh hành động. | Dùng if / elif / else tự chọn đúng chính sách ưu đãi. |
| Đơn hàng 15 ly khác nhau | Phải copy-paste phép cộng 15 lần rất dài và dễ sai sót. | Dùng vòng lặp for cộng dồn và đóng gói vào hàm def. |

#### 🧭 HÀNH TRÌNH 4 GIAI ĐOẠN XỬ LÝ MỘT ĐƠN HÀNG TỰ ĐỘNG
- **BƯỚC 1 · Làm sạch đầu vào:** Cắt khoảng trắng, đưa về chữ thường bằng phương thức chuỗi str.
- **BƯỚC 2 · Tra cứu giá bán:** Dùng từ điển dict ánh xạ tên món → đơn giá tức thì.
- **BƯỚC 3 · Lặp & Xét ưu đãi:** Cộng dồn qua vòng lặp for rồi rẽ nhánh if/elif/else.
- **BƯỚC 4 · Đóng gói & Xuất bill:** Đưa vào hàm def tái sử dụng và in hóa đơn đẹp với f-string.

### 2. Ví dụ khởi động & Giải mã từng dòng: Một hóa đơn thông minh

Đoạn mã dưới đây cho thấy sự gọn gàng khi kết hợp `dict` và `f-string`. Hãy nhấn **▶ Run** để xem kết quả ngay trong trình duyệt.

#### ☕ PYTHON · Ví dụ 01
```python
ten_khach = "An"
bang_gia = {"Cà phê sữa": 25000, "Trà đào": 35000}
don_hang = ["Cà phê sữa", "Trà đào"]
tong_tien = bang_gia[don_hang[0]] + bang_gia[don_hang[1]]
print(f"Khách {ten_khach} gọi {len(don_hang)} món, tạm tính: {tong_tien}đ")
```
**Kết quả in ra (Output):**
```text
Khách An gọi 2 món, tạm tính: 60000đ
```

### Bảng giải mã từng dòng mã nguồn:

| Dòng lệnh | Cơ chế thực thi của Python | Ý nghĩa tại NeuTech Coffee |
| :--- | :--- | :--- |
| bang_gia = {"Cà phê sữa": 25000,...} | Khởi tạo từ điển dict ánh xạ cặp tên món: đơn giá. | Lưu bảng giá niêm yết của quán để tra cứu theo tên. |
| don_hang = ["Cà phê sữa", "Trà đào"] | Tạo list chứa các món khách đặt (cho phép trùng món). | Giỏ hàng thực tế trên phiếu order của bàn. |
| bang_gia[don_hang[0]] | Lấy phần tử đầu tiên ("Cà phê sữa") rồi tra giá trong dict (25000). | Tính tiền từng ly; ở Mục 06 ta sẽ thay cách cộng tay này bằng vòng lặp for. |
| print(f"Khách {ten_khach}...") | Chèn trực tiếp giá trị biến và hàm len() vào chuỗi bằng f-string. | Xuất dòng thông tin hóa đơn rõ ràng cho thu ngân và khách hàng. |

> **Góc nhìn Khoa học Dữ liệu Tại sao nhà phân tích kinh doanh cần làm chủ Buổi 3?**
> Khi phân tích bảng dữ liệu bán hàng có 50.000 dòng giao dịch trong `pandas` (Buổi 4 trở đi), bạn sẽ liên tục phải chuẩn hóa cột tên sản phẩm bị gõ sai, viết hàm phân loại phân khúc khách hàng bằng `if/elif/else` và áp dụng hàm đó lên toàn bộ tập dữ liệu. Mọi kỹ năng của Buổi 3 chính là nền móng trực tiếp cho các thao tác đó.

> **💡 Lời khuyên của giảng viên:** Đừng học thuộc lòng từng cú pháp rời rạc. Với mỗi công cụ mới trong Buổi 3, hãy tự hỏi: *"Khi nào tôi cần đến nó khi xử lý một đơn hàng hoặc một bảng dữ liệu thật?"*.

### 🛡️ Câu hỏi chốt chặn qua bài (Kiểm tra trước khi qua mục tiếp theo):
**Câu hỏi:** Khi quán cần tra giá bán nhanh theo tên món (ví dụ nhập "Bạc xỉu" nhận 30000) và áp dụng nhiều mức khuyến mãi khác nhau, bộ đôi công cụ nào phù hợp nhất?

- [ ] **A.** Chỉ dùng int và tuple
- [ ] **B.** Dùng từ điển (dict) để tra cứu và if / elif / else để xét ưu đãi
- [ ] **C.** Chỉ dùng set để lưu giá bán

---

## MỤC 02/10: Các phương thức xử lý chuỗi (str)
> 📖 **Tham chiếu bài giảng:** PDF tr. 4 · **Trọng tâm:** *Làm sạch dữ liệu văn bản bị thừa khoảng trắng, sai kiểu chữ hoa/thường và tách/ghép danh sách món*

Trong khoa học dữ liệu kinh doanh, dữ liệu thô thu thập từ đơn đặt hàng online thường lộn xộn: `" cà phê ĐEN "`, `"AN"`, hoặc chuỗi các món ngăn cách bởi dấu phẩy. Python cung cấp sẵn các **phương thức (methods)** gọi bằng dấu chấm `chuoi.ten_phuong_thuc()`.

### 1. Bảng 6 phương thức chuỗi cốt lõi (PDF tr. 4)

| Phương thức | Tác dụng | Ví dụ → Kết quả |
| :--- | :--- | :--- |
| lower() | Đổi toàn bộ chuỗi thành chữ thường | "AN".lower() → "an" |
| upper() | Đổi toàn bộ chuỗi thành chữ HOA | "an".upper() → "AN" |
| strip() | Bỏ khoảng trắng thừa ở 2 đầu chuỗi | " an ".strip() → "an" |
| replace(a, b) | Thay mọi chuỗi con a bằng b | "đen".replace("đ", "b") → "ben" |
| split() | Tách chuỗi thành list (mặc định tách theo khoảng trắng) | "a b c".split() → ['a', 'b', 'c'] |
| join(list) | Ghép các chuỗi trong list thành một chuỗi | ", ".join(["a", "b"]) → "a, b" |

> **Ghi nhớ quan trọng (PDF tr. 4) Chuỗi gốc không tự thay đổi!**
> Các phương thức như `lower()`, `upper()`, `strip()`, `replace()` không làm thay đổi chuỗi gốc — chúng tạo ra một **chuỗi mới**. Muốn giữ kết quả, bạn phải gán lại vào biến: `ten = ten.strip().lower()`.

#### ☕ PYTHON · Ví dụ 02 (6 phương thức trên slide)
```python
print("AN".lower())
print("an".upper())
print(" an ".strip())
print("đen".replace("đ", "b"))
print("a b c".split())
print(", ".join(["a", "b"]))
```
**Kết quả in ra (Output):**
```text
an
AN
an
ben
['a', 'b', 'c']
a, b
```

### 2. Chuỗi bất biến (Immutability) & Mô hình bộ nhớ

Trong Python, chuỗi (`str`) là đối tượng **bất biến**. Khi bạn gọi `ten_goc.strip()`, Python tạo một đối tượng chuỗi mới trong RAM nhưng **không tự thay đổi đối tượng cũ**. Nếu bạn quên gán lại kết quả, biến `ten_goc` vẫn trỏ về chuỗi bẩn ban đầu.

#### 🧠 MÔ HÌNH BỘ NHỚ KHI XỬ LÝ CHUỖI BẤT BIẾN
- **TRƯỜNG HỢP 1: Gọi ten_goc.strip() nhưng KHÔNG gán lại:**
  - ten_goc · ── vẫn trỏ tới ──► · 0x20A1 (giữ nguyên) " Nguyễn Văn An " · 0x20B4 (bị bỏ quên) "Nguyễn Văn An"
- **TRƯỜNG HỢP 2: Gán lại qua chuỗi lệnh ten_sach = ten_goc.strip().upper():**
  - ten_sach · ── trỏ tới chuỗi mới sạch ──► · 0x20C8 (chuỗi mới) "NGUYỄN VĂN AN"
  - *💡 Quy tắc nối chuỗi phương thức (Method Chaining): Vì.strip() trả về một chuỗi mới, ta có thể gọi tiếp.lower(),.replace() ngay phía sau trên cùng một dòng!*

#### 🔄 CHUỖI LÀM SẠCH DỮ LIỆU VĂN BẢN (TEXT CLEANING PIPELINE)
1. **Dữ liệu thô** — " TRÀ ĐÀO "
2. **Cắt 2 đầu** — "TRÀ ĐÀO"
3. **Chữ thường** — "trà đào"
4. **Chuỗi chuẩn** — "trà đào"

#### ☕ PYTHON · Ví dụ 03
```python
ten_goc = "  Nguyễn Văn An  "
ten_goc.strip()  # Không gán lại -> ten_goc vẫn giữ nguyên khoảng trắng
print("Chưa gán lại:", repr(ten_goc))

ten_sach = ten_goc.strip().upper()
print("Sau chuẩn hóa:", repr(ten_sach))

chuoi_mon = "Cà phê đen, Trà đào, Bạc xỉu"
ds_mon = chuoi_mon.split(", ")
print("Tách thành list:", ds_mon)
print("Ghép lại bằng |:", " | ".join(ds_mon))
```
**Kết quả in ra (Output):**
```text
Chưa gán lại: '  Nguyễn Văn An  '
Sau chuẩn hóa: 'NGUYỄN VĂN AN'
Tách thành list: ['Cà phê đen', 'Trà đào', 'Bạc xỉu']
Ghép lại bằng |: Cà phê đen | Trà đào | Bạc xỉu
```

### 3. Lưu ý khi dùng split() và join() trong xử lý dữ liệu

| Biểu thức | Kết quả | Khác biệt quan trọng |
| :--- | :--- | :--- |
| "a b c".split() | ['a', 'b', 'c'] | Không truyền đối số: tự gom mọi khoảng trắng liên tiếp và bỏ đầu/cuối. |
| "a, b, c".split(", ") | ['a', 'b', 'c'] | Truyền ", ": tách chính xác theo dấu phẩy + cách (thường dùng đọc dữ liệu CSV). |
| ", ".join(["Đen", "Sữa"]) | "Đen, Sữa" | Cú pháp: "ký_tự_nối".join(danh_sách_chuỗi). Mọi phần tử trong list phải là str. |

> **Cạm bẫy TypeError Ghép danh sách chứa số bằng `join()`:**
> Nếu viết `", ".join([20000, 30000])`, Python báo lỗi `TypeError` vì các phần tử đang là `int`. Bạn cần chuyển từng phần tử sang chuỗi trước: `", ".join([str(g) for g in [20000, 30000]])`.

#### ✍️ 🎯 THỰC HÀNH 01 · Làm sạch tên món & ghép danh sách
```python
ten_mon_tho = "   TRÀ   ĐÀO  "
# Hãy sửa code: bỏ khoảng trắng 2 đầu, đổi chữ thường và thay "   " bằng " "
ten_mon_sach = ten_mon_tho.strip().lower().replace(..., ...)

gio_hang = ["cà phê sữa", ten_mon_sach]
hoa_don_chu = ", ".join(...)
print("Món sạch:", ten_mon_sach)
print("Giỏ hàng:", hoa_don_chu)
# Kết quả mong đợi: Món sạch: trà đào | Giỏ hàng: cà phê sữa, trà đào
```

> 💡 **Xem lời giải mẫu Thực hành 01:**
```python
ten_mon_sach = ten_mon_tho.strip().lower().replace("   ", " ")
gio_hang = ["cà phê sữa", ten_mon_sach]
hoa_don_chu = ", ".join(gio_hang)
```

> **💡 Kinh nghiệm làm sạch dữ liệu (Data Cleaning):** Trong thống kê doanh thu theo sản phẩm, nếu dữ liệu có cả `"Bạc xỉu"`, `"bạc xỉu "` và `"BẠC XỈU"`, máy tính sẽ đếm nhầm thành 3 món khác nhau! Luôn chuẩn hóa văn bản bằng `.strip().lower()` trước khi đếm hoặc tổng hợp.

### 🛡️ Câu hỏi chốt chặn qua bài (Kiểm tra trước khi qua mục tiếp theo):
**Câu hỏi:** Sau khi chạy hai dòng lệnh s = " an " và s.strip(), giá trị của biến s là gì?

- [ ] **A.** "an"
- [ ] **B.** " an " (chuỗi gốc không đổi vì chưa gán lại)
- [ ] **C.** ["an"]

---

## MỤC 03/10: Định dạng chuỗi với f-string
> 📖 **Tham chiếu bài giảng:** PDF tr. 5 · **Trọng tâm:** *Chèn trực tiếp biến số và biểu thức tính toán vào câu chữ để xuất hóa đơn, báo cáo*

Khi muốn chèn giá trị của biến vào câu chữ, cách đơn giản và dễ đọc nhất là dùng **`f-string`**: thêm chữ `f` ngay trước dấu nháy chuỗi và đặt tên biến (hoặc biểu thức) bên trong cặp dấu ngoặc nhọn `{ }`.

### 1. So sánh nối chuỗi + str() và f-string

| Cách viết | Ví dụ | Đặc điểm |
| :--- | :--- | :--- |
| Nối chuỗi + str() | "Khách " + ten + " mua " + str(so_ly) + " ly" | Dài dòng, dễ quên str() gây TypeError |
| f-string (Khuyên dùng) | f"Khách {ten} mua {so_ly} ly" | Ngắn gọn, tự chuyển đổi giá trị sang chuỗi, đọc tự nhiên |

#### ☕ PYTHON · Ví dụ 04 (PDF tr. 5)
```python
ten_khach = "An"
so_ly = 3
thanh_tien = 105000
print(f"Khách {ten_khach} mua {so_ly} ly, tổng {thanh_tien}đ")
```
**Kết quả in ra (Output):**
```text
Khách An mua 3 ly, tổng 105000đ
```

### 2. Tính biểu thức và định dạng số tài chính trong { }

Bạn có thể tính toán ngay trong `{don_gia * so_ly}` hoặc dùng định dạng sau dấu hai chấm `:` bên trong ngoặc nhọn để trình bày hóa đơn, tỷ lệ % và báo cáo tài chính chuyên nghiệp.

| Cú pháp định dạng | Ví dụ (x = 108000.5, r = 0.125) | Kết quả hiển thị | Ứng dụng kinh doanh |
| :--- | :--- | :--- | :--- |
| {x:,} | f"{108000:,}" | 108,000 | Tách hàng nghìn cho tiền tệ, dân số, lượt truy cập. |
| {x:,.0f} | f"{108000.5:,.0f}" | 108,000 | Tiền VNĐ (làm tròn số nguyên + dấu phẩy ngăn cách). |
| {x:.2f} | f"{12.3456:.2f}" | 12.35 | Giữ đúng 2 chữ số thập phân (ROI, điểm số, giá USD). |
| {r:.1%} | f"{0.125:.1%}" | 12.5% | Tự động nhân 100 và gắn ký hiệu % (tăng trưởng, chiết khấu). |

#### ☕ PYTHON · Ví dụ 05
```python
mon = "Bạc xỉu"
don_gia = 30000
so_ly = 4
giam = 0.1
thanh_toan = don_gia * so_ly * (1 - giam)
print(f"Món: {mon} | Tạm tính: {don_gia * so_ly:,}đ")
print(f"Sau giảm {giam * 100:.0f}%: {thanh_toan:,.0f}đ")
```
**Kết quả in ra (Output):**
```text
Món: Bạc xỉu | Tạm tính: 120,000đ
Sau giảm 10%: 108,000đ
```

### 3. Hai lỗi phổ biến khi mới viết f-string

#### ⚖️ So sánh trường hợp đúng & lỗi thường gặp
- **⚠️ LỖI 1: Quên tiền tố chữ f** — `print("Đơn có {so_ly} ly")` → **In ra: Đơn có {so_ly} ly** (Không báo lỗi nhưng Python xem {so_ly} là văn bản bình thường chứ không thay bằng số 3!)
- **⛔ LỖI 2: Nối + số nguyên với chuỗi** — `print("Đơn có " + so_ly + " ly")` → **TypeError: can only concatenate str** (Dùng + không tự ép int sang str. Dùng f"Đơn có {so_ly} ly" an toàn và gọn hơn hẳn.)

#### ✍️ 🎯 THỰC HÀNH 02 · In hóa đơn bằng f-string
```python
ten_khach = "Minh"
ten_mon = "Trà đào"
so_ly = 2
don_gia = 35000
tong = so_ly * don_gia
# Thay các dấu ... bằng tên biến phù hợp trong f-string:
phieu = f"Khách {...} đặt {...} ly {...} - Tổng: {...}đ"
print(phieu)
# Kết quả mong đợi: Khách Minh đặt 2 ly Trà đào - Tổng: 70000đ
```

> 💡 **Xem lời giải mẫu Thực hành 02:**
```python
phieu = f"Khách {ten_khach} đặt {so_ly} ly {ten_mon} - Tổng: {tong}đ"
```

> **Ứng dụng Báo cáo Tự động** Trong các hệ thống gửi thông báo doanh thu cuối ngày hoặc tạo tiêu đề biểu đồ động bằng `matplotlib` (`plt.title(f"Doanh thu tháng {thang}: {tong:,.0f}đ")`), `f-string` là chuẩn mực bắt buộc giúp báo cáo tự cập nhật theo số liệu mới.

### 🛡️ Câu hỏi chốt chặn qua bài (Kiểm tra trước khi qua mục tiếp theo):
**Câu hỏi:** Biểu thức nào tạo đúng chuỗi "Đơn có 3 ly" khi so_ly = 3?

- [ ] **A.** "Đơn có {so_ly} ly"
- [ ] **B.** f"Đơn có {so_ly} ly"
- [ ] **C.** f"Đơn có so_ly ly"

---

## MỤC 04/10: Từ điển (dict): Lưu trữ & tra cứu khóa–giá trị
> 📖 **Tham chiếu bài giảng:** PDF tr. 6 · **Trọng tâm:** *Ánh xạ tên món sang giá bán để tìm kiếm tức thì và cập nhật bảng giá linh hoạt*

Muốn biết *"Bạc xỉu giá bao nhiêu?"*, thay vì dò từng vị trí `[0], [1], [2]` trong một `list`, ta tra trực tiếp theo **tên món**. Cấu trúc **`dict`** (Dictionary) lưu dữ liệu thành các cặp `khóa: giá trị`, tìm kiếm cực nhanh và có thể thêm hoặc sửa dữ liệu dễ dàng.

### 1. So sánh list và dict: Khi nào dùng loại nào?

Nếu `list` giống như *dãy tủ đánh số thứ tự 0, 1, 2...* thì `dict` giống như *cuốn danh bạ tra trực tiếp theo tên*. Nhờ cấu trúc bảng băm (Hash Table) bên dưới, dù thực đơn có 10 món hay 100.000 mã hàng siêu thị, thời gian tra giá theo khóa vẫn gần như tức thì.

| Tiêu chí | list (Danh sách) | dict (Từ điển) |
| :--- | :--- | :--- |
| Cách truy cập | Theo vị trí số nguyên: ds[0], ds[-1] | Theo tên khóa (key): bang_gia["Bạc xỉu"] |
| Cặp ngoặc khai báo | Ngoặc vuông [] | Ngoặc nhọn {k: v} |
| Tính duy nhất | Cho phép trùng lặp phần tử | Key là duy nhất; gán trùng key sẽ ghi đè giá trị cũ |
| Ứng dụng điển hình | Danh sách đơn hàng theo thứ tự, chuỗi doanh thu theo ngày | Bảng giá sản phẩm, hồ sơ khách hàng, bảng đếm tần suất |

### 2. Tạo từ điển, tra cứu, sửa và thêm khóa mới (PDF tr. 6)

#### ☕ PYTHON · Ví dụ 06 (PDF tr. 6)
```python
bang_gia = {
    "Cà phê đen": 20000,
    "Cà phê sữa": 25000,
    "Bạc xỉu": 30000
}
print(bang_gia["Bạc xỉu"])        # 30000
bang_gia["Bạc xỉu"] = 32000       # sửa giá
bang_gia["Cà phê muối"] = 28000   # thêm món mới
print(bang_gia)
```
**Kết quả in ra (Output):**
```text
30000
{'Cà phê đen': 20000, 'Cà phê sữa': 25000, 'Bạc xỉu': 32000, 'Cà phê muối': 28000}
```

### 3. Phòng tránh lỗi KeyError với.get() và toán tử in

#### ⚖️ So sánh trường hợp đúng & lỗi thường gặp
- **⛔ TRUY CẬP TRỰC TIẾP d[key]** — `gia = bang_gia["Matcha"]` → **KeyError: 'Matcha'** (Chương trình lập tức dừng đột ngột! Nếu đây là máy POS thu ngân, cả phần mềm tính tiền sẽ bị treo.)
- **✅ DÙNG d.get(key, mac_dinh)** — `gia = bang_gia.get("Matcha", 0)` → **Trả về an toàn: 0** (Nếu không thấy khóa,.get() trả về giá trị mặc định 0 (hoặc None) giúp bạn chủ động báo "Món tạm hết".)

#### ☕ PYTHON · Ví dụ 07
```python
ton_kho = {"Cà phê đen": 45, "Trà đào": 12}
print("Có Trà đào?", "Trà đào" in ton_kho)
print("Tồn Trà đào:", ton_kho.get("Trà đào", 0))
print("Tồn Matcha:", ton_kho.get("Matcha", 0))
print("Các món:", list(ton_kho.keys()))
print("Tổng tồn kho:", sum(ton_kho.values()))
```
**Kết quả in ra (Output):**
```text
Có Trà đào? True
Tồn Trà đào: 12
Tồn Matcha: 0
Các món: ['Cà phê đen', 'Trà đào']
Tổng tồn kho: 57
```

> **Quy tắc Khóa (Key) Những điều cần nhớ về Key trong `dict`:**
> 1. Khóa phải là kiểu bất biến (`str`, `int`, `tuple`) — không được dùng `list` làm khóa.
> 2. Toán tử `x in bang_gia` luôn kiểm tra xem `x` có nằm trong **tập Khóa (keys)** hay không, chứ không kiểm tra giá trị (values).

#### ✍️ 🎯 THỰC HÀNH 03 · Tra cứu và cập nhật bảng giá dict
```python
bang_gia = {"Cà phê đen": 20000, "Cà phê sữa": 25000, "Bạc xỉu": 30000}
gia_sua = bang_gia[...]
bang_gia[...] = 22000       # cập nhật giá "Cà phê đen"
bang_gia["Trà đào"] = ...  # thêm món mới giá 35000

print("Giá sữa:", gia_sua)
print("Số món:", len(bang_gia))
# Kết quả mong đợi: Giá sữa: 25000 | Số món: 4
```

> 💡 **Xem lời giải mẫu Thực hành 03:**
```python
gia_sua = bang_gia["Cà phê sữa"]
bang_gia["Cà phê đen"] = 22000
bang_gia["Trà đào"] = 35000
```

> **💡 Mẹo thực tế:** Bộ 3 phương thức `.keys()` (danh sách khóa), `.values()` (danh sách giá trị) và `.items()` (danh sách cặp `(key, value)`) giúp bạn dễ dàng thống kê tổng giá trị hàng tồn kho hoặc tìm món đắt nhất chỉ trong 1 dòng lệnh.

### 🛡️ Câu hỏi chốt chặn qua bài (Kiểm tra trước khi qua mục tiếp theo):
**Câu hỏi:** Cho bang_gia = {"Cà phê đen": 20000, "Bạc xỉu": 30000}. Câu lệnh nào lấy được giá 30000?

- [ ] **A.** bang_gia[1]
- [ ] **B.** bang_gia["Bạc xỉu"]
- [ ] **C.** bang_gia("Bạc xỉu")

---

## MỤC 05/10: Câu lệnh điều kiện if / elif / else & Điều kiện một dòng
> 📖 **Tham chiếu bài giảng:** PDF tr. 7–8 · **Trọng tâm:** *Tự động xét chính sách khuyến mãi và phân loại đơn hàng theo điều kiện*

Quy tắc ưu đãi tại quán (PDF tr. 7): *"Nếu là thành viên thì giảm 10%; nếu không, hóa đơn từ 50.000đ trở lên thì tặng nước; còn lại tính giá thường."*

#### 🔄 LUỒNG KIỂM TRA TỪ TRÊN XUỐNG CỦA IF / ELIF / ELSE
1. **1. if la_thanh_vien:** — Đúng → Giảm 10% (Dừng)
2. **2. elif tong_tien >= 50000:** — Đúng → Tặng nước (Dừng)
3. **3. else:** — Còn lại → Giá niêm yết

### 1. Cú pháp bắt buộc & câu điều kiện một dòng (PDF tr. 7–8)

- Mỗi dòng `if`, `elif`, `else` phải kết thúc bằng **dấu hai chấm `:`**.
- Các lệnh thuộc khối điều kiện phải **lùi đầu dòng (thụt lề 4 dấu cách)**. Lệnh không lùi đầu dòng (như `print("Cảm ơn quý khách!")`) sẽ luôn chạy sau khi thoát khỏi khối `if/elif/else`.
- **Viết gọn trên một dòng (Ternary):** `loai_don = "đơn lớn" if so_ly > 10 else "đơn nhỏ"`.

#### ☕ PYTHON · Ví dụ 08 (PDF tr. 8)
```python
la_thanh_vien = False
tong_tien = 80000

if la_thanh_vien:
    print("Giảm 10% cho thành viên")
elif tong_tien >= 50000:
    print("Tặng 1 ly trà miễn phí")
else:
    print("Tính theo giá niêm yết")

print("Cảm ơn quý khách!")

so_ly = 12
loai_don = "đơn lớn" if so_ly > 10 else "đơn nhỏ"
print(loai_don)
```
**Kết quả in ra (Output):**
```text
Tặng 1 ly trà miễn phí
Cảm ơn quý khách!
đơn lớn
```

### 2. Thứ tự kiểm tra ưu tiên & Bẫy đảo ngược ngưỡng

> **Nguyên tắc nhánh duy nhất** `if → elif → else` kiểm tra từ trên xuống; hễ gặp điều kiện đúng đầu tiên thì chạy nhánh đó và **bỏ qua các nhánh còn lại**. Vì vậy khi phân hạng khách hàng theo điểm tích lũy, luôn kiểm tra ngưỡng cao nhất trước.

#### 🧱 THỨ TỰ PHÂN TẦNG ƯU TIÊN XÉT HẠNG KHÁCH HÀNG
- **[BẬC 1 (Cao nhất)] `if diem >= 100:`:** Kiểm tra điều kiện chặt nhất trước → Hạng Vàng (giảm 15%).
- **[BẬC 2 (Trung bình)] `elif diem >= 50:`:** Chỉ chạy khi diem < 100 và diem >= 50 → Hạng Bạc (giảm 5%).
- **[BẬC 3 (Mặc định)] `else:`:** Mọi trường hợp còn lại (diem < 50) → Hạng Thường (0%).

#### ⚖️ So sánh trường hợp đúng & lỗi thường gặp
- **⛔ VIẾT SAI THỨ TỰ (Ngưỡng thấp trước)** — `if diem >= 50: hang = "Bạc" elif diem >= 100: hang = "Vàng"` → **Kết quả sai: "Bạc"** (Vì 120 >= 50 đúng ngay ở dòng đầu nên Python dừng luôn; nhánh >= 100 trở thành mã chết không bao giờ chạy!)
- **✅ VIẾT ĐÚNG THỨ TỰ (Ngưỡng cao trước)** — `if diem >= 100: hang = "Vàng" elif diem >= 50: hang = "Bạc"` → **Kết quả đúng: "Vàng"** (Kiểm tra từ ngưỡng khắt khe nhất xuống ngưỡng dễ hơn để mỗi bậc đều có cơ hội khớp chính xác.)

#### ☕ PYTHON · Ví dụ 09
```python
diem_tich_luy = 120
if diem_tich_luy >= 100:
    hang = "Vàng (giảm 15%)"
elif diem_tich_luy >= 50:
    hang = "Bạc (giảm 5%)"
else:
    hang = "Thường (0%)"
print("Hạng thành viên:", hang)
```
**Kết quả in ra (Output):**
```text
Hạng thành viên: Vàng (giảm 15%)
```

### 3. Kết hợp nhiều điều kiện với and, or, not

Khi chính sách kinh doanh đòi hỏi thỏa mãn đồng thời nhiều tiêu chí (ví dụ: miễn phí giao hàng nếu đơn từ 100.000đ **VÀ** ở nội thành, **HOẶC** là khách VIP), ta kết nối các biểu thức bằng toán tử logic:

#### ☕ PYTHON · Ví dụ bổ sung (Điều kiện kết hợp and / or)
```python
tong_tien = 110000
noi_thanh = True
la_vip = False

if (tong_tien >= 100000 and noi_thanh) or la_vip:
    phi_ship = 0
else:
    phi_ship = 15000

print(f"Phí giao hàng: {phi_ship:,}đ")
```
**Kết quả in ra (Output):**
```text
Phí giao hàng: 0đ
```

#### ✍️ 🎯 THỰC HÀNH 04 · Kiểm tra ưu đãi NeuTech Coffee
```python
la_thanh_vien = False
tong_tien = 120000

# Khách là thành viên -> "Giảm 10%"
# Không phải thành viên nhưng hóa đơn >= 100000 -> "Tặng nước"
# Còn lại -> "Giá thường"
if ...:
    uu_dai = "Giảm 10%"
elif tong_tien >= ...:
    uu_dai = "Tặng nước"
else:
    uu_dai = "Giá thường"

print("Ưu đãi áp dụng:", uu_dai)
# Kết quả mong đợi: Ưu đãi áp dụng: Tặng nước
```

> 💡 **Xem lời giải mẫu Thực hành 04:**
```python
if la_thanh_vien:
    uu_dai = "Giảm 10%"
elif tong_tien >= 100000:
    uu_dai = "Tặng nước"
else:
    uu_dai = "Giá thường"
```

> **💡 Mẹo tránh lỗi cú pháp:** Trong Python, **lùi đầu dòng (thụt lề 4 dấu cách)** thay thế hoàn toàn cặp ngoặc nhọn `{ }` của C/Java để xác định khối lệnh. Thụt lề lệch dù chỉ 1 dấu cách sẽ gây `IndentationError`.

### 🛡️ Câu hỏi chốt chặn qua bài (Kiểm tra trước khi qua mục tiếp theo):
**Câu hỏi:** Nếu cả điều kiện ở if và điều kiện ở elif cùng đúng (True), Python sẽ thực hiện thế nào?

- [ ] **A.** Chạy cả hai khối lệnh if và elif
- [ ] **B.** Chỉ chạy khối lệnh của if đầu tiên và bỏ qua elif/else
- [ ] **C.** Báo lỗi cú pháp

---

## MỤC 06/10: Vòng lặp for & Duyệt dữ liệu
> 📖 **Tham chiếu bài giảng:** PDF tr. 11–12 · **Trọng tâm:** *Làm cùng một việc cho từng món trong đơn hàng và tính tổng tích lũy tự động*

Thay vì viết lệnh pha chế 3 lần cho 3 ly, dùng vòng lặp **`for`** để thực hiện cùng một thao tác cho từng phần tử. Vòng lặp `for` duyệt được mọi đối tượng có khả năng lặp (iterable): `list`, `tuple`, `range`, `set`, chuỗi (`str`), và `dict`.

### 1. Đối tượng duyệt được (Iterable) & Lệnh lặp cơ bản (PDF tr. 12)

| Đối tượng | Có duyệt bằng for? | Phần tử nhận được mỗi vòng lặp |
| :--- | :--- | :--- |
| list / tuple / set | ✓ Có | Từng phần tử trong tập hợp (ví dụ từng tên món). |
| str (Chuỗi) | ✓ Có | Từng ký tự đơn lẻ trong chuỗi ("N", "e", "u"...). |
| range(n) | ✓ Có | Dãy số nguyên từ 0 đến n - 1 (ví dụ range(3) → 0, 1, 2). |
| dict | ✓ Có | Mặc định duyệt qua từng Key; dùng.items() để lấy cả (key, value). |
| int / float / bool | ✗ Không (TypeError) | Số đơn lẻ không phải tập hợp! Muốn lặp 5 lần phải viết for i in range(5):. |

#### ☕ PYTHON · Ví dụ 10 (PDF tr. 12)
```python
don_hang = ["Cà phê sữa", "Trà đào", "Cà phê sữa"]
for ly in don_hang:
    print("Đang pha:", ly)
print("Xong đơn!")
```
**Kết quả in ra (Output):**
```text
Đang pha: Cà phê sữa
Đang pha: Trà đào
Đang pha: Cà phê sữa
Xong đơn!
```

### 2. Mẫu tích lũy (Accumulator Pattern), range() & Lọc điều kiện

Để tính tổng doanh thu từ một danh sách, ta luôn khởi tạo biến tích lũy `tong = 0` **bên ngoài** vòng lặp, sau đó cộng dồn `tong += gia` ở mỗi vòng.

#### 🧭 DÒNG CHẢY BIẾN tong QUA TỪNG VÒNG LẶP
- **KHỞI TẠO · tong = 0:** Đặt biến tích lũy về 0 trước khi bước vào vòng lặp.
- **VÒNG 1 · "Cà phê sữa":** tong = 0 + 25000→ 25000
- **VÒNG 2 · "Trà đào":** tong = 25000 + 35000→ 60000
- **VÒNG 3 · "Cà phê sữa":** tong = 60000 + 25000→ 85000

> **Cạm bẫy kinh điển Đặt `tong = 0` BÊN TRONG vòng lặp!**
> Nếu viết `tong = 0` thụt lề bên trong thân vòng `for`, mỗi lượt lặp biến `tong` lại bị xóa về 0 và kết quả cuối cùng chỉ còn giá trị của phần tử cuối cùng!

#### ☕ PYTHON · Ví dụ 11 (Tích lũy, lọc & duyệt dict)
```python
doanh_thu_ngay = [1200000, 1450000, 980000, 1750000]
tong = 0
so_ngay_dat_kpi = 0
for dt in doanh_thu_ngay:
    tong += dt
    if dt >= 1200000:
        so_ngay_dat_kpi += 1
print(f"Tổng 4 ngày: {tong:,}đ | Số ngày đạt KPI: {so_ngay_dat_kpi}")

bang_gia = {"Cà phê đen": 20000, "Trà đào": 35000}
for mon, gia in bang_gia.items():
    print(f"- {mon}: {gia:,}đ")
```
**Kết quả in ra (Output):**
```text
Tổng 4 ngày: 5,380,000đ | Số ngày đạt KPI: 3
- Cà phê đen: 20,000đ
- Trà đào: 35,000đ
```

#### ✍️ 🎯 THỰC HÀNH 05 · Tính tiền đơn hàng bằng for (Luyện tập 2)
```python
don_hang = ["Cà phê sữa", "Trà đào", "Cà phê sữa"]
bang_gia = {"Cà phê sữa": 25000, "Trà đào": 35000}

tong = ...
for mon in ...:
    tong = tong + bang_gia[...]

print("Tổng hóa đơn:", tong, "đ")
# Kết quả mong đợi: Tổng hóa đơn: 85000 đ
```

> 💡 **Xem lời giải mẫu Thực hành 05:**
```python
tong = 0
for mon in don_hang:
    tong = tong + bang_gia[mon]
```

> **💡 Mẹo đọc mã nguồn nhanh:** Bất cứ khi nào thấy mẫu `ket_qua = 0` (hoặc `ds = []`) ngay phía trên một vòng `for`, đó là dấu hiệu của **bộ tích lũy** dùng để tính tổng, đếm số lượng thỏa điều kiện hoặc lọc dữ liệu.

### 🛡️ Câu hỏi chốt chặn qua bài (Kiểm tra trước khi qua mục tiếp theo):
**Câu hỏi:** Đối tượng nào dưới đây KHÔNG thể duyệt trực tiếp bằng câu lệnh for x in obj:?

- [ ] **A.** Chuỗi "NeuTech" (str)
- [ ] **B.** Số nguyên 10 (int)
- [ ] **C.** Danh sách ["Đen", "Sữa"] (list)

---

## MỤC 07/10: Vòng lặp while & Kiểm soát điều kiện dừng
> 📖 **Tham chiếu bài giảng:** PDF tr. 13 · **Trọng tâm:** *Lặp theo điều kiện trạng thái và phòng tránh vòng lặp vô hạn*

Khi chưa biết trước chính xác số lần lặp mà chỉ biết **điều kiện tiếp tục** (ví dụ: *"còn ly cần pha thì tiếp tục pha"* hoặc *"còn đủ bột cà phê thì phục vụ tiếp"*), ta dùng vòng lặp **`while`**.

### 1. Cơ chế hoạt động của while (PDF tr. 13)

#### 🔄 CHU TRÌNH VÒNG LẶP WHILE (KIỂM TRA TRƯỚC KHI CHẠY)
1. **Khởi tạo** — so_ly_con = 3
2. **Kiểm tra điều kiện** — so_ly_con > 0?
3. **Chạy thân & Giảm** — print(...); -= 1
4. **Thoát vòng lặp** — In "Hết đơn!"

#### ⚖️ So sánh trường hợp đúng & lỗi thường gặp
- **⛔ QUÊN CẬP NHẬT BIẾN ĐIỀU KIỆN** — `so_ly_con = 3 while so_ly_con > 0: print("Còn", so_ly_con)` → **Treo máy (Infinite Loop)** (Giá trị so_ly_con mãi mãi là 3 (> 0). Điều kiện không bao giờ sai nên chương trình lặp bất tận!)
- **✅ TIẾN TỚI ĐIỀU KIỆN DỪNG** — `so_ly_con = 3 while so_ly_con > 0: print("Còn", so_ly_con) so_ly_con -= 1` → **Chạy đúng 3 lần rồi dừng** (Mỗi lượt so_ly_con giảm đi 1 (3 → 2 → 1 → 0). Khi bằng 0, 0 > 0 là False và vòng lặp thoát.)

#### ☕ PYTHON · Ví dụ 12 (PDF tr. 13)
```python
so_ly_con = 3

while so_ly_con > 0:
    print("Còn", so_ly_con, "ly cần pha")
    so_ly_con -= 1   # bớt 1 mỗi vòng

print("Hết đơn!")
```
**Kết quả in ra (Output):**
```text
Còn 3 ly cần pha
Còn 2 ly cần pha
Còn 1 ly cần pha
Hết đơn!
```

### 2. Chiến lược chọn for vs while & Kiểm soát tồn kho

| Tiêu chí | Dùng for khi... | Dùng while khi... |
| :--- | :--- | :--- |
| Số lần lặp | Đã biết trước tập dữ liệu hoặc số lần (duyệt list, dict, range(10)). | Chưa biết trước bao nhiêu lần; chỉ biết điều kiện tiếp tục/dừng. |
| Ví dụ kinh doanh | Tính tổng hóa đơn của 100 đơn hàng hôm qua. | Pha cà phê cho đến khi hết 500g bột hoặc đạt đủ mục tiêu doanh thu. |

#### ☕ PYTHON · Ví dụ 13
```python
bot_ca_phe_gram = 100
so_ly_pha_duoc = 0

while bot_ca_phe_gram >= 30:
    bot_ca_phe_gram -= 30
    so_ly_pha_duoc += 1

print(f"Đã pha được {so_ly_pha_duoc} ly, còn dư {bot_ca_phe_gram}g bột.")
```
**Kết quả in ra (Output):**
```text
Đã pha được 3 ly, còn dư 10g bột.
```

### 3. Điều khiển luồng nâng cao: break và continue

Trong vòng lặp `for` hoặc `while`, bạn có thể dùng `break` để **thoát hẳn vòng lặp ngay lập tức** (khi gặp sự cố hoặc đã đạt ngưỡng), và `continue` để **bỏ qua phần còn lại của lượt hiện tại** và nhảy sang lượt tiếp theo (ví dụ bỏ qua đơn bị hủy).

#### ☕ PYTHON · Ví dụ bổ sung (break & continue)
```python
don_hang_ngay = [45000, -1, 60000, 80000, 50000]  # -1 là đơn hủy
tong = 0
for tien in don_hang_ngay:
    if tien < 0:
        continue  # Bỏ qua đơn hủy
    tong += tien
    if tong >= 150000:
        print("Đã đạt KPI ca sáng:", tong)
        break     # Dừng kiểm tra sớm khi đạt mục tiêu
```
**Kết quả in ra (Output):**
```text
Đã đạt KPI ca sáng: 185000
```

#### ✍️ 🎯 THỰC HÀNH 07 · Đếm số ngày đạt mục tiêu doanh thu bằng while
```python
tich_luy = 0
so_ngay = 0
doanh_thu_ngay = 1500000
muc_tieu = 5000000

# Lặp khi tích lũy còn nhỏ hơn mục tiêu
while tich_luy < ...:
    tich_luy += doanh_thu_ngay
    so_ngay += ...

print(f"Cần {so_ngay} ngày để đạt {tich_luy:,}đ")
# Kết quả mong đợi: Cần 4 ngày để đạt 6,000,000đ
```

> 💡 **Xem lời giải mẫu Thực hành 07:**
```python
while tich_luy < muc_tieu:
    tich_luy += doanh_thu_ngay
    so_ngay += 1
```

> **💡 Mẹo bảo vệ:** Khi dùng `while`, hãy luôn kiểm tra 2 câu hỏi trước khi bấm Run: (1) Biến trong điều kiện có giá trị khởi tạo chưa? (2) Bên trong thân vòng lặp có câu lệnh nào làm điều kiện tiến dần tới `False` không?

### 🛡️ Câu hỏi chốt chặn qua bài (Kiểm tra trước khi qua mục tiếp theo):
**Câu hỏi:** Trong vòng lặp while so_ly_con > 0:, điều gì xảy ra nếu lập trình viên quên viết dòng so_ly_con -= 1?

- [ ] **A.** Vòng lặp chạy đúng 1 lần rồi tự thoát
- [ ] **B.** Vòng lặp chạy mãi mãi (vô hạn)
- [ ] **C.** Python tự động giảm so_ly_con xuống 0

---

## MỤC 08/10: Hàm (def) & Cơ chế return
> 📖 **Tham chiếu bài giảng:** PDF tr. 16–17 · **Trọng tâm:** *Đóng gói công thức pha chế thành hàm tái sử dụng nhiều lần*

Trong quán cà phê, ta đặt tên cho cả quy trình tính tiền; mỗi khi cần chỉ việc gọi tên. **Hàm (function)** là một nhóm câu lệnh có tên, khai báo bằng từ khóa `def`, nhận đầu vào qua tham số trong `()` và trả về kết quả qua từ khóa `return`.

### 1. Tại sao phải đóng gói thành Hàm? (Nguyên tắc DRY)

Trong kỹ nghệ phần mềm và phân tích dữ liệu, nguyên tắc **DRY (Don't Repeat Yourself — Đừng lặp lại chính mình)** khuyên ta đóng gói những đoạn mã dùng đi dùng lại thành hàm:

- **1. Tái sử dụng tức thì:** Viết công thức tính hóa đơn 1 lần, gọi dùng lại cho hàng nghìn đơn hàng khác nhau.
- **2. Sửa một nơi, đúng mọi chỗ:** Khi thuế VAT đổi từ 8% sang 10%, chỉ cần sửa đúng 1 dòng bên trong hàm thay vì dò sửa 50 chỗ.
- **3. Dễ đọc & chia nhóm làm việc:** Mỗi hàm đảm nhận một nhiệm vụ rõ ràng (`lam_sach_ten`, `tinh_hoa_don`, `xuat_bao_cao`).

### 2. Khai báo hàm, Tham số vs. Đối số (PDF tr. 17)

| Thành phần | Ví dụ trong code | Vai trò |
| :--- | :--- | :--- |
| Từ khóa def & Tên hàm | def tinh_thanh_tien(...): | Đặt tên theo chuẩn snake_case, kết thúc bằng dấu:. |
| Tham số (Parameter) | don_gia, so_luong | Tên biến đại diện khai báo trong ngoặc () lúc định nghĩa hàm. |
| Đối số (Argument) | 25000, 3 | Giá trị thực tế truyền vào khi gọi hàm tinh_thanh_tien(25000, 3). |
| Lệnh return | return don_gia * so_luong | Trả kết quả ra ngoài cho nơi gọi hàm và kết thúc hàm ngay lập tức. |

#### ☕ PYTHON · Ví dụ 14 (PDF tr. 17)
```python
def tinh_thanh_tien(don_gia, so_luong):
    return don_gia * so_luong

print(tinh_thanh_tien(25000, 3))
print(tinh_thanh_tien(35000, 2))
```
**Kết quả in ra (Output):**
```text
75000
70000
```

### 3. Phân biệt triệt để: return và print()

> **return vs. print()** `print()` chỉ hiển thị ra màn hình và không trả về giá trị tính toán (hàm không có `return` sẽ trả về `None`). Muốn dùng tiếp kết quả để cộng dồn vào doanh thu hay tính chiết khấu, bắt buộc phải dùng `return`.

#### ⚖️ So sánh trường hợp đúng & lỗi thường gặp
- **⛔ CHỈ DÙNG print() TRONG HÀM** — `def f(g, s): print(g * s) kq = f(25000, 2) + f(35000, 1)` → **TypeError: None + None** (Hàm chỉ in ra màn hình rồi trả về None. Phép cộng None + None lập tức báo lỗi!)
- **✅ DÙNG return TRẢ GIÁ TRỊ** — `def f(g, s): return g * s kq = f(25000, 2) + f(35000, 1)` → **kq = 85000** (Giá trị số được đưa về cho biểu thức bên ngoài để tiếp tục tính thuế, chiết khấu hoặc lưu vào cột dữ liệu.)

#### ☕ PYTHON · Ví dụ 15
```python
def tinh_co_return(gia, sl):
    return gia * sl

def chi_in_khong_return(gia, sl):
    print("Đang in bên trong:", gia * sl)

tien_sua = tinh_co_return(25000, 2)
tien_tra = tinh_co_return(35000, 1)
print("Tổng cộng dùng được:", tien_sua + tien_tra)

ket_qua_rong = chi_in_khong_return(25000, 2)
print("Giá trị trả về khi không có return:", ket_qua_rong)
```
**Kết quả in ra (Output):**
```text
Tổng cộng dùng được: 85000
Đang in bên trong: 50000
Giá trị trả về khi không có return: None
```

> **Phạm vi biến (Local Scope)** Biến tạo bên trong thân hàm (như biến `tong` trong `tinh_tien_sau_giam`) chỉ tồn tại **cục bộ** khi hàm đang chạy. Ngoài ra, mọi lệnh viết ngay sau `return` trong cùng một khối sẽ bị bỏ qua không bao giờ thực thi.

#### ✍️ 🎯 THỰC HÀNH 06 · Viết hàm tính tiền sau giảm giá
```python
def tinh_tien_sau_giam(don_gia, so_ly, ty_le_giam):
    tong = don_gia * ...
    phai_tra = tong * (1 - ...)
    return ...

ket_qua = tinh_tien_sau_giam(30000, 4, 0.1)
print(f"Phải trả: {ket_qua}đ")
# Kết quả mong đợi: Phải trả: 108000.0đ
```

> 💡 **Xem lời giải mẫu Thực hành 06:**
```python
def tinh_tien_sau_giam(don_gia, so_ly, ty_le_giam):
    tong = don_gia * so_ly
    phai_tra = tong * (1 - ty_le_giam)
    return phai_tra
```

> **💡 Quy tắc vàng thiết kế hàm:** Một hàm tốt nên **nhận dữ liệu qua tham số** và **trả kết quả qua `return`**; hãy để phần in ấn `print()` cho đoạn mã gọi hàm bên ngoài xử lý!

### 🛡️ Câu hỏi chốt chặn qua bài (Kiểm tra trước khi qua mục tiếp theo):
**Câu hỏi:** Nếu viết một hàm chỉ dùng print(a * b) mà không có lệnh return, khi gán kq = ten_ham(5, 3) thì biến kq nhận giá trị gì?

- [ ] **A.** 15
- [ ] **B.** None
- [ ] **C.** "15"

---

## MỤC 09/10: Tham số tùy chọn & Hàm trả về nhiều giá trị
> 📖 **Tham chiếu bài giảng:** PDF tr. 18–19 · **Trọng tâm:** *Thiết kế hàm linh hoạt với giá trị mặc định và giải nén tuple kết quả*

Trong thực tế, phần lớn khách hàng thanh toán không có mã giảm giá, chỉ một số ít có ưu đãi. Thay vì luôn phải truyền `0` mỗi lần gọi hàm, ta có thể đặt giá trị mặc định cho tham số tùy chọn.

### 1. Tham số bắt buộc & Tham số tùy chọn (PDF tr. 18)

> **Quy tắc sắp xếp tham số** Trong định nghĩa hàm `def tinh_hoa_don(tong, giam_gia=0):`, `tong` là tham số bắt buộc, `giam_gia=0` là tham số tùy chọn. **Mọi tham số tùy chọn bắt buộc phải đứng sau tham số bắt buộc.**

#### 🧱 QUY TẮC VÀNG SẮP XẾP THAM SỐ TRONG KHAI BÁO HÀM
- **[VỊ TRÍ TRƯỚC] `tien_hang`:** Tham số bắt buộc (không có dấu =). Người gọi hàm bắt buộc phải truyền.
- **[VỊ TRÍ SAU] `phi_ship=15000, giam_gia=0`:** Tham số tùy chọn (có giá trị mặc định sau =). Nếu không truyền, dùng mặc định.

> **Cạm bẫy SyntaxError Đặt tham số mặc định đứng trước tham số bắt buộc:**
> Nếu viết `def tinh_hoa_don(giam_gia=0, tong):`, Python sẽ báo lỗi cú pháp ngay từ lúc định nghĩa hàm (`SyntaxError: parameter without a default follows parameter with a default`).

#### ☕ PYTHON · Ví dụ 16 (PDF tr. 18)
```python
def tinh_hoa_don(tong, giam_gia=0):
    return tong * (1 - giam_gia)

print(tinh_hoa_don(100000))       # dùng mặc định giam_gia=0
print(tinh_hoa_don(100000, 0.1))  # truyền giam_gia=0.1
```
**Kết quả in ra (Output):**
```text
100000
90000.0
```

### 2. Hàm trả về nhiều giá trị qua tuple (PDF tr. 19)

Hàm Python thực chất chỉ trả về **một đối tượng**, nhưng ta có thể viết `return so_ly, tong` để trả về một **`tuple`** chứa nhiều giá trị cùng lúc, rồi giải nén trực tiếp vào nhiều biến ở bên ngoài.

> **Tuple Packing & Unpacking** Khi hàm chạy `return so_ly, tong`, Python tự động đóng gói thành cặp `(3, 85000)`. Ở dòng gọi hàm, phép gán `so_ly, tong = thong_ke_don(don, bang_gia)` giải nén theo đúng thứ tự: biến trái nhận phần tử đầu, biến phải nhận phần tử thứ hai.

#### ☕ PYTHON · Ví dụ 17 (PDF tr. 19)
```python
bang_gia = {"Cà phê sữa": 25000, "Trà đào": 35000}

def thong_ke_don(don, bang_gia):
    so_ly = len(don)
    tong = sum(bang_gia[ly] for ly in don)
    return so_ly, tong   # trả về tuple

don = ["Cà phê sữa", "Trà đào", "Cà phê sữa"]
so_ly, tong = thong_ke_don(don, bang_gia)
print(f"Đơn có {so_ly} ly, tổng {tong}đ")
```
**Kết quả in ra (Output):**
```text
Đơn có 3 ly, tổng 85000đ
```

### 3. Ba cách truyền đối số linh hoạt (Positional, Default & Keyword)

| Cách gọi | Ví dụ (def tinh_don_giao(tien_hang, phi_ship=15000, giam_gia=0)) | Ưu điểm |
| :--- | :--- | :--- |
| Dùng mặc định | tinh_don_giao(100000) | Ngắn gọn nhất cho 80% trường hợp thông thường. |
| Theo vị trí (Positional) | tinh_don_giao(100000, 0, 0.1) | Nhanh nhưng phải nhớ đúng thứ tự từng tham số. |
| Theo tên (Keyword) | tinh_don_giao(100000, giam_gia=0.2) | Bỏ qua tham số ở giữa (phi_ship) mà vẫn rất rõ nghĩa! |

#### ☕ PYTHON · Ví dụ 18
```python
def tinh_don_giao(tien_hang, phi_ship=15000, giam_gia=0):
    return tien_hang * (1 - giam_gia) + phi_ship

print("Đơn thường:", tinh_don_giao(100000))
print("Freeship & giảm 10%:", tinh_don_giao(100000, phi_ship=0, giam_gia=0.1))
print("Chỉ truyền giam_gia:", tinh_don_giao(100000, giam_gia=0.2))
```
**Kết quả in ra (Output):**
```text
Đơn thường: 115000
Freeship & giảm 10%: 90000.0
Chỉ truyền giam_gia: 95000.0
```

#### ✍️ 🎯 THỰC HÀNH 08 · Hàm tham số mặc định trả về 2 giá trị
```python
def tinh_bill_chi_tiet(don_gia, so_ly, giam_gia=...):
    tam_tinh = don_gia * so_ly
    thanh_toan = tam_tinh * (1 - giam_gia)
    return ..., ...

goc, cuoi = tinh_bill_chi_tiet(30000, 3, giam_gia=0.1)
print(f"Tạm tính: {goc:,}đ | Phải trả: {cuoi:,.0f}đ")
# Kết quả mong đợi: Tạm tính: 90,000đ | Phải trả: 81,000đ
```

> 💡 **Xem lời giải mẫu Thực hành 08:**
```python
def tinh_bill_chi_tiet(don_gia, so_ly, giam_gia=0):
    tam_tinh = don_gia * so_ly
    thanh_toan = tam_tinh * (1 - giam_gia)
    return tam_tinh, thanh_toan
```

> **💡 Liên hệ thư viện Khoa học Dữ liệu:** Trong `pandas` và `scikit-learn` (các buổi học tiếp theo), một hàm thường có tới 10–20 tham số tùy chọn có sẵn giá trị mặc định (ví dụ `sep=","`, `test_size=0.2`). Bạn chỉ cần truyền đúng tham số muốn thay đổi bằng Keyword Arguments!

### 🛡️ Câu hỏi chốt chặn qua bài (Kiểm tra trước khi qua mục tiếp theo):
**Câu hỏi:** Khi một hàm kết thúc bằng return so_ly, tong, Python thực chất trả về đối tượng kiểu gì?

- [ ] **A.** list
- [ ] **B.** tuple
- [ ] **C.** dict

---

## MỤC 10/10: Bài tập mẫu tổng hợp có lời giải
> 📖 **Tham chiếu bài giảng:** PDF tr. 9–10, 14–15, 20–21, 25 · **Trọng tâm:** *Ba bài luyện tập chính thức trong giáo trình PDF và bài toán thống kê ca bán hàng*

Mục cuối cùng kết nối toàn bộ kiến thức của Buổi 2 và Buổi 3: phương thức chuỗi, từ điển `dict`, câu lệnh điều kiện `if/elif/else`, vòng lặp `for`, hàm `def` và `f-string`.

### 1. Luyện tập 1 — Kiểm tra ưu đãi (PDF tr. 9–10)

#### ☕ PYTHON · Ví dụ 19 (Luyện tập 1)
```python
la_thanh_vien = True
tong_tien = 120000

if la_thanh_vien:
    print("Giảm 10%")
elif tong_tien >= 100000:
    print("Tặng nước")
else:
    print("Giá thường")
```
**Kết quả in ra (Output):**
```text
Giảm 10%
```

### 2. Luyện tập 2 — Tính tiền một đơn hàng (PDF tr. 14–15)

#### ☕ PYTHON · Ví dụ 20 (Luyện tập 2)
```python
bang_gia = {"Cà phê sữa": 25000, "Trà đào": 35000}
don_hang = ["Cà phê sữa", "Trà đào", "Cà phê sữa"]

tong = 0
for mon in don_hang:
    tong = tong + bang_gia[mon]

print("Tổng hóa đơn:", tong, "đ")
```
**Kết quả in ra (Output):**
```text
Tổng hóa đơn: 85000 đ
```

### 3. Luyện tập 3 — Hàm tính hóa đơn hoàn chỉnh (PDF tr. 20–21)

#### ☕ PYTHON · Ví dụ 21 (Luyện tập 3)
```python
bang_gia = {"Cà phê sữa": 25000, "Trà đào": 35000}

def tinh_hoa_don(don_hang, la_thanh_vien):
    tong = 0
    for mon in don_hang:
        tong += bang_gia[mon]
    if la_thanh_vien:
        tong = tong * 0.9
    return tong

don_hang = ["Cà phê sữa", "Trà đào", "Cà phê sữa"]
tong_tien = tinh_hoa_don(don_hang, True)
print(f"Tổng hóa đơn: {tong_tien}đ")
```
**Kết quả in ra (Output):**
```text
Tổng hóa đơn: 76500.0đ
```

### 4. Ví dụ mở rộng — Thống kê ca bán hàng NeuTech Coffee

#### ☕ PYTHON · Ví dụ 22 (Tổng hợp mở rộng)
```python
bang_gia = {
    "cà phê đen": 20000,
    "cà phê sữa": 25000,
    "bạc xỉu": 30000,
    "trà đào": 35000
}

def xu_ly_don(ten_khach_tho, chuoi_mon, la_thanh_vien=False):
    ten_khach = ten_khach_tho.strip().title()
    ds_mon = [m.strip().lower() for m in chuoi_mon.split(",")]
    tong = 0
    for mon in ds_mon:
        tong += bang_gia.get(mon, 0)
    if la_thanh_vien:
        tong = tong * 0.9
    return ten_khach, len(ds_mon), tong

ca_sang = [
    ("  an ", "Cà phê sữa, Trà đào", True),
    ("bình", "Bạc xỉu, Bạc xỉu, Cà phê đen", False),
]

tong_ca = 0
for khach, mon_str, vip in ca_sang:
    ten, sl, tien = xu_ly_don(khach, mon_str, vip)
    tong_ca += tien
    print(f"Khách {ten}: {sl} ly -> {tien:,.0f}đ")

print(f"Tổng doanh thu ca sáng: {tong_ca:,.0f}đ")
```
**Kết quả in ra (Output):**
```text
Khách An: 2 ly -> 54,000đ
Khách Bình: 3 ly -> 80,000đ
Tổng doanh thu ca sáng: 134,000đ
```

### Giải mã kiến trúc hàm xu_ly_don() trong Ví dụ 22:

| Thành phần mã nguồn | Kiến thức vận dụng | Tác dụng thực tế |
| :--- | :--- | :--- |
| ten_khach_tho.strip().title() | Phương thức chuỗi (Mục 02) | Biến " an " thành "An" gọn đẹp. |
| [m.strip().lower() for m in...] | split() + List Comprehension | Tách chuỗi món và chuẩn hóa chữ thường để khớp khóa dict. |
| bang_gia.get(mon, 0) | Tra cứu dict an toàn (Mục 04) | Tránh lỗi KeyError nếu khách nhập tên món không tồn tại. |
| if la_thanh_vien: tong *= 0.9 | Rẽ nhánh if + Tham số mặc định | Tự động giảm 10% nếu là thành viên; mặc định là False. |
| return ten_khach, len(ds_mon), tong | Trả về tuple nhiều giá trị (Mục 09) | Giải nén một lượt ra 3 biến ở vòng lặp thống kê ca bán hàng. |

### 5. Bản đồ tổng kết toàn diện Python cơ bản (PDF tr. 25)

| Nhóm kiến thức | Công cụ cốt lõi | Mục tiêu khi phân tích dữ liệu |
| :--- | :--- | :--- |
| Dữ liệu & Chuỗi | int, float, str, bool; strip, lower, split, join; f-string | Làm sạch dữ liệu thô và trình bày báo cáo số liệu. |
| Cấu trúc dữ liệu | list, tuple, set, dict; indexing, slicing,.get() | Lưu bảng dữ liệu, danh sách đơn hàng và bảng tra cứu nhanh. |
| Điều khiển luồng | if / elif / else; for, while, break, continue | Phân loại nhóm khách hàng và xử lý hàng loạt giao dịch. |
| Đóng gói quy trình | def, tham số mặc định, return (1 hoặc nhiều giá trị) | Tái sử dụng logic nghiệp vụ và chuẩn bị cho pandas (Buổi 4). |

> **Bước tiếp theo (PDF tr. 25) Sẵn sàng cho hệ sinh thái Phân tích Dữ liệu!**
> Từ Buổi 4 trở đi, bạn sẽ làm quen với **`NumPy`**, **`pandas`** và **`matplotlib`** — những thư viện giúp xử lý hàng trăm nghìn dòng dữ liệu bảng chỉ bằng vài dòng lệnh Python. Mọi kỹ năng về `dict`, hàm `def`, chuỗi và logic điều kiện bạn vừa nắm vững ở Buổi 3 sẽ được áp dụng trực tiếp vào dữ liệu thật!

> **🎉 Chúc mừng bạn đã hoàn thành 10 mục lý thuyết của Buổi 3!** Trả lời câu kiểm tra cuối để mở khóa bài tổng kết 8 câu và nhận **Chứng nhận Hoàn thành Buổi 3**.

### 🛡️ Câu hỏi chốt chặn qua bài (Kiểm tra trước khi qua mục tiếp theo):
**Câu hỏi:** Trong Luyện tập 3 (bang_gia = {"Cà phê sữa": 25000, "Trà đào": 35000}), nếu don_hang = ["Cà phê sữa", "Trà đào", "Cà phê sữa"] và la_thanh_vien = True, hàm tinh_hoa_don trả về bao nhiêu?

- [ ] **A.** 85000
- [ ] **B.** 76500.0
- [ ] **C.** 60000

---

## ĐÁNH GIÁ CUỐI BÀI: Kiểm tra tổng kết & Chứng nhận hoàn thành
> Để nhận chứng nhận hoàn thành bài học, người học cần hoàn thành **10/10 mục học** và trả lời đúng **tối thiểu 7/8 câu hỏi tổng kết**.

### Câu 1. Phương thức nào đổi toàn bộ chuỗi thành chữ thường?
- [ ] **A.** upper()
- [ ] **B.** lower()
- [ ] **C.** strip()

### Câu 2. Phương thức strip() dùng để làm gì với chuỗi?
- [ ] **A.** Bỏ khoảng trắng ở hai đầu chuỗi
- [ ] **B.** Tách chuỗi thành list
- [ ] **C.** Đổi chữ thường thành chữ hoa

### Câu 3. Cách viết nào tạo f-string chèn biến ten đúng?
- [ ] **A.** "Khách {ten}"
- [ ] **B.** f"Khách {ten}"
- [ ] **C.** f"Khách ten"

### Câu 4. Cho bang_gia = {"Bạc xỉu": 30000}, cách lấy giá "Bạc xỉu" là gì?
- [ ] **A.** bang_gia[0]
- [ ] **B.** bang_gia["Bạc xỉu"]
- [ ] **C.** bang_gia(0)

### Câu 5. Khối lệnh bên trong if được xác định bằng gì?
- [ ] **A.** Dấu ngoặc nhọn {}
- [ ] **B.** Việc lùi đầu dòng (thụt lề)
- [ ] **C.** Dấu chấm phẩy ;

### Câu 6. Đối tượng nào KHÔNG thể duyệt trực tiếp bằng vòng lặp for?
- [ ] **A.** list
- [ ] **B.** str (chuỗi)
- [ ] **C.** int (số nguyên)

### Câu 7. Cho def tinh_hoa_don(tong, giam_gia=0):. Phát biểu nào đúng?
- [ ] **A.** Không truyền giam_gia thì dùng mặc định 0
- [ ] **B.** Tham số giam_gia là bắt buộc
- [ ] **C.** Tham số tùy chọn đứng trước tham số bắt buộc

### Câu 8. Khi hàm viết return so_ly, tong, Python trả về kiểu dữ liệu gì?
- [ ] **A.** list
- [ ] **B.** tuple
- [ ] **C.** dict

---

## 🎓 Mẫu chứng nhận hoàn thành bài học (Certificate Format)
Khi sinh viên đạt từ 7/8 câu trở lên và hoàn thành đầy đủ 10 mục học, hệ thống sẽ cấp mã chứng nhận offline và cho phép xuất ảnh PNG chứng nhận (`CHỨNG NHẬN HOÀN THÀNH BÀI HỌC`) theo mẫu:
```text
CHỨNG NHẬN HOÀN THÀNH BÀI HỌC
Bài 3: Giới thiệu ngôn ngữ lập trình Python (Phần 2)
Họ và tên: [Họ tên học viên]
Mã học viên: [Mã sinh viên]   |   Lớp / Khóa: [Mã lớp]
Hoàn thành: 10/10 mục học và [Điểm]/8 câu kiểm tra cuối bài
Mã chứng nhận: B3-[Năm]-[MãHexNgẫuNhiên]
Hình thức: tự đánh giá offline trong trình duyệt; hoàn thành lộ trình bài học.
```

---

## 🔑 Bảng đáp án & Giải thích (Answer Key)

### 1. Đáp án câu hỏi chốt chặn từng mục (10 Checkpoints)
| Mục | Tiêu đề chuyên đề | Đáp án | Giải thích ngắn gọn |
| :---: | :--- | :---: | :--- |
| **01** | Từ dữ liệu đơn lẻ đến quy trình tự động | **B** | Từ điển (dict) giúp tra giá theo tên món và if/elif/else giúp xét các mức ưu đãi. |
| **02** | Các phương thức xử lý chuỗi (str) | **B** | Phương thức chuỗi tạo chuỗi mới chứ không sửa chuỗi gốc, nên s vẫn là ' an '. |
| **03** | Định dạng chuỗi với f-string | **B** | Phải có chữ f trước dấu nháy và tên biến đặt trong dấu {}. |
| **04** | Từ điển (dict): Lưu trữ & tra cứu khóa–giá trị | **B** | Truy cập phần tử của dict bằng ngoặc vuông chứa tên khóa: bang_gia['Bạc xỉu']. |
| **05** | Câu lệnh điều kiện if / elif / else & Điều kiện một dòng | **B** | if/elif/else kiểm tra từ trên xuống và chỉ chạy nhánh đúng đầu tiên. |
| **06** | Vòng lặp for & Duyệt dữ liệu | **B** | Số nguyên (int) không duyệt trực tiếp được bằng for; cần dùng range(10). |
| **07** | Vòng lặp while & Kiểm soát điều kiện dừng | **B** | Điều kiện so_ly_con > 0 luôn đúng dẫn đến vòng lặp vô hạn. |
| **08** | Hàm (def) & Cơ chế return | **B** | Hàm không có câu lệnh return sẽ mặc định trả về None. |
| **09** | Tham số tùy chọn & Hàm trả về nhiều giá trị | **B** | return so_ly, tong tự động đóng gói các giá trị thành một tuple. |
| **10** | Bài tập mẫu tổng hợp có lời giải | **B** | Tổng 25000 + 35000 + 25000 = 85000; giảm 10% còn 76500.0. |

### 2. Tổng hợp lời giải 8 bài thực hành điền chỗ trống trong bài giảng
#### Bài thực hành 01 (Mục 02)
```python
ten_mon_sach = ten_mon_tho.strip().lower().replace("   ", " ")
gio_hang = ["cà phê sữa", ten_mon_sach]
hoa_don_chu = ", ".join(gio_hang)
```

#### Bài thực hành 02 (Mục 03)
```python
phieu = f"Khách {ten_khach} đặt {so_ly} ly {ten_mon} - Tổng: {tong}đ"
```

#### Bài thực hành 03 (Mục 04)
```python
gia_sua = bang_gia["Cà phê sữa"]
bang_gia["Cà phê đen"] = 22000
bang_gia["Trà đào"] = 35000
```

#### Bài thực hành 04 (Mục 05)
```python
if la_thanh_vien:
    uu_dai = "Giảm 10%"
elif tong_tien >= 100000:
    uu_dai = "Tặng nước"
else:
    uu_dai = "Giá thường"
```

#### Bài thực hành 05 (Mục 06)
```python
tong = 0
for mon in don_hang:
    tong = tong + bang_gia[mon]
```

#### Bài thực hành 06 (Mục 07)
```python
while tich_luy < muc_tieu:
    tich_luy += doanh_thu_ngay
    so_ngay += 1
```

#### Bài thực hành 07 (Mục 08)
```python
def tinh_tien_sau_giam(don_gia, so_ly, ty_le_giam):
    tong = don_gia * so_ly
    phai_tra = tong * (1 - ty_le_giam)
    return phai_tra
```

#### Bài thực hành 08 (Mục 09)
```python
def tinh_bill_chi_tiet(don_gia, so_ly, giam_gia=0):
    tam_tinh = don_gia * so_ly
    thanh_toan = tam_tinh * (1 - giam_gia)
    return tam_tinh, thanh_toan
```

### 3. Đáp án bài kiểm tra tổng kết cuối bài (8 câu Quiz)
| Câu | Đáp án đúng | Chi tiết phương án |
| :---: | :---: | :--- |
| **1** | **B** | lower() |
| **2** | **A** | Bỏ khoảng trắng ở hai đầu chuỗi |
| **3** | **B** | f"Khách {ten}" |
| **4** | **B** | bang_gia["Bạc xỉu"] |
| **5** | **B** | Việc lùi đầu dòng (thụt lề) |
| **6** | **C** | int (số nguyên) |
| **7** | **A** | Không truyền giam_gia thì dùng mặc định 0 |
| **8** | **B** | tuple |
