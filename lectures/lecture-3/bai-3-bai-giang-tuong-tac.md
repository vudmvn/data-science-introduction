# Giáo Trình Bài Giảng Tương Tác — Bài 3: Giới thiệu ngôn ngữ lập trình Python (Phần 2)
## Học phần: Khoa học Dữ liệu Cơ bản trong Kinh tế & Kinh doanh (FDA.6.1.2.01.V) — NEU

> **Giao diện bài giảng tương tác trực tuyến:** [`bai-3-bai-giang-tuong-tac.html`](./bai-3-bai-giang-tuong-tac.html)  
> **Tài liệu học tập nguồn:** `Bài 3_Giới thiệu ngôn ngữ lập trình Python_B2.pdf` (25 trang)  
> **Bộ đề trắc nghiệm tự chấm:** [`bai-3-quiz-tu-cham.md`](./bai-3-quiz-tu-cham.md) · [`bai-3-quiz-dap-an.md`](./bai-3-quiz-dap-an.md)  
> **Bộ 10 bài tập tự làm thực hành:** [`bai-3-bai-tap-tu-lam.md`](./bai-3-bai-tap-tu-lam.md) · [`bai-3-bai-tap-dap-an.md`](./bai-3-bai-tap-dap-an.md)  
> **Bối cảnh kinh doanh xuyên suốt:** Chuỗi cửa hàng cà phê giả định **NeuTech Coffee**

---

## 📌 Tổng quan lộ trình học tập tuần tự (10 mục học)
Mỗi mục học tương ứng với một khối kiến thức trọng tâm từ slide bài giảng Buổi 3. Người học cần vượt qua câu hỏi chốt chặn (Checkpoint) của từng mục để mở khóa mục tiếp theo.

| Mục | Tiêu đề chuyên đề | Trang PDF | Khái niệm cốt lõi | Số khối code |
| :---: | :--- | :---: | :--- | :---: |
| **01** | **Từ dữ liệu đơn lẻ đến quy trình tự động** | tr. 1–2 | Kết nối Buổi 2 → Buổi 3; 3 trụ cột điều khiển luồng & đóng gói hàm | 1 khối |
| **02** | **Các phương thức xử lý chuỗi (`str`)** | tr. 4 | `lower()`, `upper()`, `strip()`, `replace()`, `split()`, `join()`, tính bất biến | 3 khối |
| **03** | **Định dạng chuỗi với `f-string`** | tr. 5 | Chèn biến `{bien}`, biểu thức trong ngoặc nhọn, định dạng số báo cáo | 3 khối |
| **04** | **Từ điển (`dict`) & Tra cứu khóa–giá trị** | tr. 6 | Cặp `key: value`, tra cứu, cập nhật, thêm khóa mới, `.get()`, `in` | 3 khối |
| **05** | **Câu lệnh điều kiện `if / elif / else`** | tr. 7–8 | Rẽ nhánh theo điều kiện, dấu `:`, thụt lề, điều kiện một dòng (ternary) | 3 khối |
| **06** | **Vòng lặp `for` & Duyệt dữ liệu** | tr. 11–12 | Iterable (`list`, `tuple`, `range`, `set`, `str`, `dict`), mẫu cộng dồn | 3 khối |
| **07** | **Vòng lặp `while` & Điều kiện dừng** | tr. 13 | Lặp theo điều kiện, toán tử `-=`, phòng tránh vòng lặp vô hạn | 2 khối |
| **08** | **Hàm (`def`) & Cơ chế `return`** | tr. 16–17 | Khai báo `def`, tham số vs. đối số, phân biệt `return` và `print()` | 3 khối |
| **09** | **Tham số tùy chọn & Trả về nhiều giá trị** | tr. 18–19 | Giá trị mặc định `giam_gia=0`, trả về `tuple`, giải nén biến | 3 khối |
| **10** | **Bài tập mẫu tổng hợp có lời giải** | tr. 9–10, 14–15, 20–21, 25 | Luyện tập 1, 2, 3 trong PDF và hệ thống tính hóa đơn ca bán hàng | 4 khối |
| | **TỔNG CỘNG** | **25 trang** | **Hoàn chỉnh nền tảng Python lập trình ứng dụng kinh doanh** | **28 khối (22 ví dụ + 6 thực hành)** |

---

## MỤC 01/10: Từ dữ liệu đơn lẻ đến quy trình tự động
> 📖 **Tham chiếu bài giảng:** PDF tr. 1–2 · **Chủ đề chính:** *Tổng quan Buổi 3 — Vận hành NeuTech Coffee bằng Python*

Ở Buổi 2, chúng ta đã biết lưu tên món, giá bán bằng biến đơn và nhóm món bằng `list`, `tuple`, `set`. Tuy nhiên, một quán cà phê thực tế không chỉ lưu từng biến rời rạc mà cần **xử lý tự động**: chuẩn hóa tên món khách nhập, tra giá nhanh theo tên, áp dụng đúng mức ưu đãi cho từng đối tượng khách, xử lý hàng chục ly trong một đơn và đóng gói công thức tính hóa đơn để nhân viên thu ngân dùng lại mỗi ngày.

### 💡 Ba trụ cột nội dung của Buổi 3:
- **Phần 3.1 — Chuỗi, Từ điển & Điều kiện:** Làm sạch dữ liệu văn bản (`lower`, `strip`, `replace`, `split`, `join`), định dạng hóa đơn đẹp (`f-string`), tra cứu bảng giá (`dict`) và ra quyết định nghiệp vụ (`if / elif / else`).
- **Phần 3.2 — Vòng lặp `for` và `while`:** Tự động hóa thao tác lặp lại trên toàn bộ đơn hàng thay vì viết thủ công từng dòng.
- **Phần 3.3 — Hàm (`def`) trong Python:** Đóng gói quy trình tính tiền thành công thức tái sử dụng với tham số bắt buộc, tham số mặc định và kết quả trả về nhiều giá trị.

> 📌 **Ghi chú trọng tâm:** Mọi khái niệm trong Buổi 3 đều xoay quanh bài toán vận hành **NeuTech Coffee** — kết hợp các mảnh ghép ở Buổi 2 thành một máy tính hóa đơn hoàn chỉnh.

### 💻 Mã nguồn thực hành & Ví dụ Python:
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

### 🛡️ Câu hỏi chốt chặn qua bài (Kiểm tra trước khi qua mục tiếp theo):
**Câu hỏi:** Khi quán cần tra giá bán nhanh theo tên món (ví dụ nhập `"Bạc xỉu"` nhận `30000`) và áp dụng nhiều mức khuyến mãi khác nhau, bộ đôi công cụ nào trong Buổi 3 phù hợp nhất?

- [ ] **A.** Chỉ dùng `int` và `tuple`
- [ ] **B.** Dùng từ điển (`dict`) để tra cứu và `if / elif / else` để xét ưu đãi
- [ ] **C.** Chỉ dùng `set` để lưu giá bán

---

## MỤC 02/10: Các phương thức xử lý chuỗi (`str`)
> 📖 **Tham chiếu bài giảng:** PDF tr. 4 · **Chủ đề chính:** *Làm sạch và biến đổi văn bản với string methods*

Dữ liệu văn bản thu thập từ biểu mẫu, ứng dụng đặt hàng hoặc file Excel thường không đồng nhất: tên khách hàng có thể dư dấu cách ở hai đầu (`"  An  "`), gõ lẫn chữ hoa/thường (`"cà PHÊ sữa"`), hoặc chứa nhiều món gộp chung trong một ô (`"Đen, Sữa, Đào"`). Python cung cấp các **phương thức (methods)** gắn liền với kiểu chuỗi `str` để xử lý nhanh chóng.

### 💡 6 phương thức chuỗi cốt lõi (PDF tr. 4):
| Phương thức | Tác dụng | Ví dụ | Kết quả |
| :--- | :--- | :--- | :--- |
| `lower()` | Đổi toàn bộ chuỗi thành chữ thường | `"AN".lower()` | `"an"` |
| `upper()` | Đổi toàn bộ chuỗi thành chữ HOA | `"an".upper()` | `"AN"` |
| `strip()` | Bỏ khoảng trắng (và xuống dòng) ở 2 đầu | `" an ".strip()` | `"an"` |
| `replace(a, b)` | Thay mọi chuỗi con `a` bằng `b` | `"đen".replace("đ", "b")` | `"ben"` |
| `split()` | Tách chuỗi thành `list` theo dấu phân cách | `"a b c".split()` | `['a', 'b', 'c']` |
| `join(list)` | Ghép các phần tử chuỗi trong `list` thành 1 chuỗi | `", ".join(["a", "b"])` | `"a, b"` |

> ⚠️ **Lưu ý cực kỳ quan trọng (Tính bất biến của `str`):** Các phương thức như `lower()`, `upper()`, `strip()`, `replace()` **không làm thay đổi chuỗi gốc** — chúng tạo ra một **chuỗi mới**. Muốn giữ kết quả sau xử lý, bạn bắt buộc phải gán lại vào biến (ví dụ: `ten = ten.strip().lower()`).

### Chuẩn hóa dữ liệu đầu vào trước khi tra cứu
Trong thực tế, người dùng có thể nhập `"  BẠC XỈU "` trong khi bảng giá lưu khóa `"bạc xỉu"`. Nếu không gọi `.strip().lower()`, việc tra cứu sẽ thất bại. Ngoài ra, có thể kết hợp `split(",")` để tách danh sách các món từ một chuỗi CSV đơn giản, và dùng `", ".join(ds)` để ghép lại thành chuỗi đẹp khi in hóa đơn.

### 💻 Mã nguồn thực hành & Ví dụ Python:
#### ☕ PYTHON · Ví dụ 02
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

#### ☕ PYTHON · Ví dụ 03
```python
ten_goc = "  Nguyễn Văn An  "
ten_goc.strip()          # Tạo chuỗi mới nhưng không gán lại!
print("Chưa gán lại:", repr(ten_goc))

ten_sach = ten_goc.strip().upper()
print("Sau chuẩn hóa:", repr(ten_sach))

chuoi_mon = "Cà phê đen, Trà đào, Bạc xỉu"
ds_mon = chuoi_mon.split(", ")
print("Danh sách tách được:", ds_mon)
print("Ghép lại bằng dấu |:", " | ".join(ds_mon))
```
**Kết quả in ra (Output):**
```text
Chưa gán lại: '  Nguyễn Văn An  '
Sau chuẩn hóa: 'NGUYỄN VĂN AN'
Danh sách tách được: ['Cà phê đen', 'Trà đào', 'Bạc xỉu']
Ghép lại bằng dấu |: Cà phê đen | Trà đào | Bạc xỉu
```

#### 🎯 THỰC HÀNH 01 · Làm sạch chuỗi & ghép danh sách món
**Mã nguồn khởi đầu (Điền vào chỗ trống `...`):**
```python
ten_mon_tho = "   TRÀ   ĐÀO  "
# Yêu cầu 1: Bỏ khoảng trắng 2 đầu bằng strip(), đổi thành chữ thường bằng lower(),
# rồi thay 3 dấu cách giữa hai chữ thành 1 dấu cách bằng replace("   ", " "):
ten_mon_sach = ten_mon_tho.strip().lower().replace(..., ...)

# Yêu cầu 2: Ghép danh sách món bằng dấu ", " sử dụng phương thức join():
gio_hang = ["cà phê sữa", ten_mon_sach]
hoa_don_chu = ", ".join(...)
print("Món sạch:", ten_mon_sach)
print("Giỏ hàng:", hoa_don_chu)
# Kết quả mong đợi:
# Món sạch: trà đào
# Giỏ hàng: cà phê sữa, trà đào
```
**Lời giải hoàn chỉnh:**
```python
ten_mon_tho = "   TRÀ   ĐÀO  "
ten_mon_sach = ten_mon_tho.strip().lower().replace("   ", " ")
gio_hang = ["cà phê sữa", ten_mon_sach]
hoa_don_chu = ", ".join(gio_hang)
print("Món sạch:", ten_mon_sach)
print("Giỏ hàng:", hoa_don_chu)
```
**Kết quả chạy trên Console:**
```text
Món sạch: trà đào
Giỏ hàng: cà phê sữa, trà đào
```

### 🛡️ Câu hỏi chốt chặn qua bài (Kiểm tra trước khi qua mục tiếp theo):
**Câu hỏi:** Sau khi chạy hai dòng lệnh `s = " an "` và `s.strip()`, giá trị của biến `s` là gì?

- [ ] **A.** `"an"`
- [ ] **B.** `" an "` (chuỗi gốc không đổi vì chưa gán lại)
- [ ] **C.** `["an"]`

---

## MỤC 03/10: Định dạng chuỗi với `f-string`
> 📖 **Tham chiếu bài giảng:** PDF tr. 5 · **Chủ đề chính:** *Chèn biến và biểu thức trực tiếp vào chuỗi*

Ở Buổi 2, để ghép số vào chuỗi ta phải viết khá dài dòng: `str(so_ly) + " ly, tổng " + str(thanh_tien) + "đ"`. Từ Python 3.6 trở đi, cách đơn giản, hiện đại và dễ đọc nhất là dùng **f-string** (formatted string literal): đặt chữ `f` (hoặc `F`) ngay trước dấu nháy mở chuỗi và đặt tên biến hoặc biểu thức trong cặp ngoặc nhọn `{ }`.

### 💡 So sánh nối chuỗi truyền thống và `f-string`:
| Cách viết | Ví dụ | Ưu / Nhược điểm |
| :--- | :--- | :--- |
| Nối chuỗi `+ str()` | `"Khách " + ten + " mua " + str(so_ly) + " ly"` | Dễ thiếu dấu cách, phải tự ép kiểu `str()` cho mọi số |
| Dùng `f-string` | `f"Khách {ten} mua {so_ly} ly"` | Gọn gàng, tự chuyển giá trị sang chuỗi, cho phép tính trực tiếp trong `{}` |

### Tính toán và định dạng số bên trong `{ }`
Không chỉ chèn tên biến, bên trong `{ }` của `f-string` có thể viết biểu thức Python (ví dụ `{don_gia * so_ly}`) hoặc định dạng số cho báo cáo tài chính:
- `{ty_le:.2f}`: làm tròn hiển thị 2 chữ số thập phân (ví dụ `16.67`).
- `{thanh_tien:,}`: thêm dấu phẩy ngăn cách hàng nghìn (ví dụ `105,000`).

> ⚠️ **Lưu ý lỗi hay gặp:** Nếu quên chữ `f` ở trước dấu nháy (`"Khách {ten_khach}"`), Python sẽ in nguyên chữ `{ten_khach}` thay vì giá trị của biến `ten_khach`!

### 💻 Mã nguồn thực hành & Ví dụ Python:
#### ☕ PYTHON · Ví dụ 04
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

#### 🎯 THỰC HÀNH 02 · In phiếu hóa đơn bằng `f-string`
**Mã nguồn khởi đầu (Điền vào chỗ trống `...`):**
```python
ten_khach = "Minh"
ten_mon = "Trà đào"
so_ly = 2
don_gia = 35000
tong = so_ly * don_gia
# Hãy hoàn thành f-string bên dưới để in đúng mẫu:
# Khách Minh đặt 2 ly Trà đào - Tổng: 70000đ
phieu = f"Khách {...} đặt {...} ly {...} - Tổng: {...}đ"
print(phieu)
```
**Lời giải hoàn chỉnh:**
```python
ten_khach = "Minh"
ten_mon = "Trà đào"
so_ly = 2
don_gia = 35000
tong = so_ly * don_gia
phieu = f"Khách {ten_khach} đặt {so_ly} ly {ten_mon} - Tổng: {tong}đ"
print(phieu)
```
**Kết quả chạy trên Console:**
```text
Khách Minh đặt 2 ly Trà đào - Tổng: 70000đ
```

### 🛡️ Câu hỏi chốt chặn qua bài (Kiểm tra trước khi qua mục tiếp theo):
**Câu hỏi:** Biểu thức nào tạo đúng chuỗi `"Đơn có 3 ly"` khi `so_ly = 3`?

- [ ] **A.** `"Đơn có {so_ly} ly"`
- [ ] **B.** `f"Đơn có {so_ly} ly"`
- [ ] **C.** `f"Đơn có so_ly ly"`

---

## MỤC 04/10: Từ điển (`dict`) — Lưu trữ & tra cứu khóa–giá trị
> 📖 **Tham chiếu bài giảng:** PDF tr. 6 · **Chủ đề chính:** *Cấu trúc Dictionary để tra cứu dữ liệu kinh doanh*

Nếu dùng `list` để lưu bảng giá `["Cà phê đen", 20000, "Cà phê sữa", 25000]`, bạn phải nhớ món nào ở vị trí số mấy. Trong Python, **từ điển (`dict`)** lưu dữ liệu theo từng cặp **`khóa : giá trị` (`key : value`)** trong cặp ngoặc nhọn `{ }`. Khi muốn biết `"Bạc xỉu giá bao nhiêu?"`, bạn chỉ cần tra trực tiếp theo tên khóa `"Bạc xỉu"`.

### 💡 Đặc tính và thao tác cốt lõi trên `dict`:
- **Tạo từ điển:** `bang_gia = {"Cà phê đen": 20000, "Bạc xỉu": 30000}`
- **Tra cứu giá trị:** `bang_gia["Bạc xỉu"]` → `30000` (tốc độ tra cứu rất nhanh $O(1)$).
- **Sửa giá trị của khóa đã có:** `bang_gia["Bạc xỉu"] = 32000`
- **Thêm cặp khóa–giá trị mới:** `bang_gia["Cà phê muối"] = 28000` (cùng cú pháp gán; khóa chưa tồn tại sẽ tự động được thêm vào).
- **Tra cứu an toàn với `.get(key, default)`:** Nếu khóa không có trong từ điển, `bang_gia["Trà tắc"]` gây lỗi `KeyError`, còn `bang_gia.get("Trà tắc", 0)` trả về `0` một cách an toàn.
- **Kiểm tra khóa tồn tại:** `"Bạc xỉu" in bang_gia` trả về `True` hoặc `False`.

| Cấu trúc | Cách truy cập | Tính chất | Tình huống phù hợp |
| :--- | :--- | :--- | :--- |
| `list` | Theo chỉ số nguyên `0, 1, 2...` | Giữ thứ tự danh sách | Lưu danh sách các món trong một đơn hàng |
| `dict` | Theo tên khóa (`"Bạc xỉu"`) | Ánh xạ `khóa → giá trị`, khóa không trùng | Lưu bảng giá, thông tin khách hàng, tồn kho theo mã SP |

### 💻 Mã nguồn thực hành & Ví dụ Python:
#### ☕ PYTHON · Ví dụ 06
```python
bang_gia = {
    "Cà phê đen": 20000,
    "Cà phê sữa": 25000,
    "Bạc xỉu": 30000
}
print(bang_gia["Bạc xỉu"])        # 30000
bang_gia["Bạc xỉu"] = 32000       # sửa giá
bang_gia["Cà phê muối"] = 28000   # thêm món
print(bang_gia)
```
**Kết quả in ra (Output):**
```text
30000
{'Cà phê đen': 20000, 'Cà phê sữa': 25000, 'Bạc xỉu': 32000, 'Cà phê muối': 28000}
```

#### ☕ PYTHON · Ví dụ 07
```python
ton_kho = {"Cà phê đen": 45, "Trà đào": 12}
print("Có Trà đào không?", "Trà đào" in ton_kho)
print("Số lượng Trà đào:", ton_kho.get("Trà đào", 0))
print("Số lượng Matcha:", ton_kho.get("Matcha", 0))
print("Danh sách món:", list(ton_kho.keys()))
```
**Kết quả in ra (Output):**
```text
Có Trà đào không? True
Số lượng Trà đào: 12
Số lượng Matcha: 0
Danh sách món: ['Cà phê đen', 'Trà đào']
```

#### 🎯 THỰC HÀNH 03 · Tra cứu và cập nhật bảng giá `dict`
**Mã nguồn khởi đầu (Điền vào chỗ trống `...`):**
```python
bang_gia = {"Cà phê đen": 20000, "Cà phê sữa": 25000, "Bạc xỉu": 30000}
# Yêu cầu 1: Lấy giá của "Cà phê sữa" lưu vào biến gia_sua:
gia_sua = bang_gia[...]

# Yêu cầu 2: Cập nhật giá "Cà phê đen" lên 22000:
bang_gia[...] = 22000

# Yêu cầu 3: Thêm món mới "Trà đào" với giá 35000:
bang_gia["Trà đào"] = ...

print("Giá sữa:", gia_sua)
print("Số món hiện tại:", len(bang_gia))
print("Bảng giá mới:", bang_gia)
# Kết quả mong đợi: Giá sữa: 25000 | Số món hiện tại: 4
```
**Lời giải hoàn chỉnh:**
```python
bang_gia = {"Cà phê đen": 20000, "Cà phê sữa": 25000, "Bạc xỉu": 30000}
gia_sua = bang_gia["Cà phê sữa"]
bang_gia["Cà phê đen"] = 22000
bang_gia["Trà đào"] = 35000
print("Giá sữa:", gia_sua)
print("Số món hiện tại:", len(bang_gia))
print("Bảng giá mới:", bang_gia)
```
**Kết quả chạy trên Console:**
```text
Giá sữa: 25000
Số món hiện tại: 4
Bảng giá mới: {'Cà phê đen': 22000, 'Cà phê sữa': 25000, 'Bạc xỉu': 30000, 'Trà đào': 35000}
```

### 🛡️ Câu hỏi chốt chặn qua bài (Kiểm tra trước khi qua mục tiếp theo):
**Câu hỏi:** Cho `bang_gia = {"Cà phê đen": 20000, "Bạc xỉu": 30000}`. Câu lệnh nào lấy được giá `30000`?

- [ ] **A.** `bang_gia[1]`
- [ ] **B.** `bang_gia["Bạc xỉu"]`
- [ ] **C.** `bang_gia("Bạc xỉu")`

---

## MỤC 05/10: Câu lệnh điều kiện `if / elif / else` & Biểu thức một dòng
> 📖 **Tham chiếu bài giảng:** PDF tr. 7–8 · **Chủ đề chính:** *Điều khiển rẽ nhánh theo quy tắc kinh doanh*

Chương trình thực tế luôn phải ra quyết định dựa trên dữ liệu: *"Nếu là thành viên thì giảm 10%; nếu không, hóa đơn từ 50.000đ trở lên thì tặng trà miễn phí; còn lại tính theo giá niêm yết."* Cấu trúc **`if / elif / else`** giúp Python thực thi đúng nhánh phù hợp.

### 💡 Quy tắc cú pháp bắt buộc (PDF tr. 7–8):
1. **Dấu hai chấm `:`** đặt ở cuối mỗi dòng `if`, `elif`, `else`.
2. **Thụt lề (Indentation):** Các lệnh nằm trong nhánh điều kiện phải **lùi đầu dòng đồng nhất** (chuẩn 4 dấu cách). Lùi sai hoặc quên lùi sẽ gây `IndentationError`.
3. **Thứ tự kiểm tra từ trên xuống:** `if → elif → else` kiểm tra tuần tự từ trên xuống dưới; hễ gặp điều kiện **đúng đầu tiên** thì thực thi nhánh đó và **bỏ qua toàn bộ các nhánh còn lại**.

### Biểu thức điều kiện một dòng (Ternary Expression)
Khi chỉ cần chọn giữa hai giá trị đơn giản cho một biến, ta có thể viết gọn trên một dòng theo cú pháp:
`<giá_trị_nếu_đúng> if <điều_kiện> else <giá_trị_nếu_sai>`
Ví dụ: `loai_don = "đơn lớn" if so_ly > 10 else "đơn nhỏ"`.

> ⚠️ **Cạm bẫy logic:** Phân biệt `if ... elif ... else` (chỉ chọn **1 nhánh duy nhất**) với việc viết nhiều `if ... if ...` nối tiếp (có thể chạy **cả hai** nếu cả hai điều kiện đều đúng). Khi thứ tự ngưỡng quan trọng (ví dụ >= 100k và >= 50k), luôn kiểm tra ngưỡng chặt hơn/lớn hơn trước!

### 💻 Mã nguồn thực hành & Ví dụ Python:
#### ☕ PYTHON · Ví dụ 08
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

# Viết gọn trên một dòng:
so_ly = 12
loai_don = "đơn lớn" if so_ly > 10 else "đơn nhỏ"
print("Phân loại:", loai_don)
```
**Kết quả in ra (Output):**
```text
Tặng 1 ly trà miễn phí
Cảm ơn quý khách!
Phân loại: đơn lớn
```

#### ☕ PYTHON · Ví dụ 09
```python
# Kiểm tra thứ tự điều kiện ưu đãi:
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

#### 🎯 THỰC HÀNH 04 · Phân nhánh ưu đãi NeuTech Coffee
**Mã nguồn khởi đầu (Điền vào chỗ trống `...`):**
```python
# Chính sách: Thành viên -> giảm 10%;
# Không phải thành viên nhưng hóa đơn >= 100000 -> tặng 1 chai nước;
# Còn lại -> giá bình thường.
la_thanh_vien = False
tong_tien = 120000

if ...:
    uu_dai = "Giảm 10%"
elif tong_tien >= ...:
    uu_dai = "Tặng nước"
else:
    uu_dai = "Giá thường"

print("Ưu đãi áp dụng:", uu_dai)
# Kết quả mong đợi: Ưu đãi áp dụng: Tặng nước
```
**Lời giải hoàn chỉnh:**
```python
la_thanh_vien = False
tong_tien = 120000

if la_thanh_vien:
    uu_dai = "Giảm 10%"
elif tong_tien >= 100000:
    uu_dai = "Tặng nước"
else:
    uu_dai = "Giá thường"

print("Ưu đãi áp dụng:", uu_dai)
```
**Kết quả chạy trên Console:**
```text
Ưu đãi áp dụng: Tặng nước
```

### 🛡️ Câu hỏi chốt chặn qua bài (Kiểm tra trước khi qua mục tiếp theo):
**Câu hỏi:** Nếu cả điều kiện ở `if` và điều kiện ở `elif` cùng đúng (`True`), Python sẽ thực hiện thế nào?

- [ ] **A.** Chạy cả hai khối lệnh `if` và `elif`
- [ ] **B.** Chỉ chạy khối lệnh của `if` đầu tiên và bỏ qua `elif`/`else`
- [ ] **C.** Báo lỗi cú pháp

---

## MỤC 06/10: Vòng lặp `for` & Duyệt dữ liệu
> 📖 **Tham chiếu bài giảng:** PDF tr. 11–12 · **Chủ đề chính:** *Lặp tự động qua mọi phần tử trong tập hợp*

Khi đơn hàng có 3 ly hay 300 ly, ta không thể viết thủ công 300 dòng `print()` hoặc 300 phép cộng. Vòng lặp **`for`** cho phép thực hiện cùng một khối lệnh lần lượt cho từng phần tử trong một đối tượng duyệt được (iterable).

### 💡 Những đối tượng nào duyệt được bằng `for`?
- **`list` & `tuple`:** Duyệt lần lượt từng phần tử theo thứ tự (`for ly in don_hang:`).
- **`range(n)` / `range(start, stop, step)`:** Duyệt dãy số nguyên (`range(1, 5)` cho `1, 2, 3, 4`).
- **`str` (chuỗi):** Duyệt từng ký tự trong chuỗi.
- **`set`:** Duyệt qua các phần tử duy nhất.
- **`dict`:** Duyệt các khóa (`for mon in bang_gia:`) hoặc duyệt cặp khóa–giá trị (`for mon, gia in bang_gia.items():`).
- ⚠️ **Lưu ý:** Kiểu số đơn lẻ như `int` hoặc `float` (ví dụ `for x in 5:`) **KHÔNG thể duyệt trực tiếp** bằng `for` (sẽ gây `TypeError: 'int' object is not iterable`; phải dùng `range(5)`).

### Mẫu tích lũy (Accumulator Pattern) trong kinh doanh
Để tính tổng hóa đơn từ danh sách món, ta luôn thực hiện 3 bước:
1. Khởi tạo biến tích lũy trước vòng lặp: `tong = 0`
2. Trong vòng lặp `for`, cộng dồn từng món: `tong += bang_gia[mon]`
3. Sau khi vòng lặp kết thúc, sử dụng hoặc in `tong`.

### 💻 Mã nguồn thực hành & Ví dụ Python:
#### ☕ PYTHON · Ví dụ 10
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

#### ☕ PYTHON · Ví dụ 11
```python
doanh_thu_ngay = [1200000, 1450000, 980000, 1750000]
tong = 0
for dt in doanh_thu_ngay:
    tong += dt
print(f"Tổng doanh thu 4 ngày: {tong:,}đ")

# Duyệt dict.items() để in menu:
bang_gia = {"Cà phê đen": 20000, "Trà đào": 35000}
for mon, gia in bang_gia.items():
    print(f"- {mon}: {gia}đ")
```
**Kết quả in ra (Output):**
```text
Tổng doanh thu 4 ngày: 5,380,000đ
- Cà phê đen: 20000đ
- Trà đào: 35000đ
```

#### 🎯 THỰC HÀNH 05 · Dùng `for` tính tổng tiền đơn hàng (Luyện tập 2)
**Mã nguồn khởi đầu (Điền vào chỗ trống `...`):**
```python
don_hang = ["Cà phê sữa", "Trà đào", "Cà phê sữa"]
bang_gia = {"Cà phê sữa": 25000, "Trà đào": 35000}

tong = ...
for mon in ...:
    tong = tong + bang_gia[...]

print("Tổng hóa đơn:", tong, "đ")
# Kết quả mong đợi: Tổng hóa đơn: 85000 đ
```
**Lời giải hoàn chỉnh:**
```python
don_hang = ["Cà phê sữa", "Trà đào", "Cà phê sữa"]
bang_gia = {"Cà phê sữa": 25000, "Trà đào": 35000}

tong = 0
for mon in don_hang:
    tong = tong + bang_gia[mon]

print("Tổng hóa đơn:", tong, "đ")
```
**Kết quả chạy trên Console:**
```text
Tổng hóa đơn: 85000 đ
```

### 🛡️ Câu hỏi chốt chặn qua bài (Kiểm tra trước khi qua mục tiếp theo):
**Câu hỏi:** Đối tượng nào dưới đây KHÔNG thể duyệt trực tiếp bằng câu lệnh `for x in obj:`?

- [ ] **A.** Chuỗi `"NeuTech"` (`str`)
- [ ] **B.** Số nguyên `10` (`int`)
- [ ] **C.** Danh sách `["Đen", "Sữa"]` (`list`)

---

## MỤC 07/10: Vòng lặp `while` & Kiểm soát điều kiện dừng
> 📖 **Tham chiếu bài giảng:** PDF tr. 13 · **Chủ đề chính:** *Lặp theo điều kiện đúng và tránh vòng lặp vô hạn*

Khác với `for` (duyệt qua từng phần tử của một tập có sẵn), vòng lặp **`while`** lặp lại khối lệnh **chừng nào điều kiện kiểm tra còn đúng (`True`)**. Khi điều kiện trở thành sai (`False`), vòng lặp mới dừng lại.

### 💡 Cấu trúc và quy tắc an toàn của `while`:
1. **Khởi tạo biến điều khiển** trước vòng lặp (ví dụ: `so_ly_con = 3`).
2. **Kiểm tra điều kiện** sau từ khóa `while` (`while so_ly_con > 0:`).
3. **Cập nhật trạng thái để tiến tới sai** bên trong thân vòng lặp (`so_ly_con -= 1`).

> ⚠️ **Cạm bẫy vòng lặp vô hạn (Infinite Loop):** Nếu quên dòng cập nhật biến điều khiển (`so_ly_con -= 1`), điều kiện `so_ly_con > 0` sẽ luôn đúng mãi mãi → chương trình bị treo và lặp vô hạn!

### Khi nào chọn `for` vs. khi nào chọn `while`?
| Tiêu chí | Vòng lặp `for` | Vòng lặp `while` |
| :--- | :--- | :--- |
| Bản chất | Duyệt hết một tập phần tử / số lần biết trước | Lặp theo điều kiện trạng thái chưa biết trước số bước |
| Ví dụ tại NeuTech Coffee | Pha từng ly trong `don_hang`; cộng tổng doanh thu 30 ngày | Pha chế đến khi hết tồn kho nguyên liệu; chờ khách nhập đúng mật khẩu |

### 💻 Mã nguồn thực hành & Ví dụ Python:
#### ☕ PYTHON · Ví dụ 12
```python
so_ly_con = 3

while so_ly_con > 0:
    print("Còn", so_ly_con, "ly cần pha")
    so_ly_con -= 1   # bớt 1 mỗi vòng để tiến tới điều kiện sai

print("Hết đơn!")
```
**Kết quả in ra (Output):**
```text
Còn 3 ly cần pha
Còn 2 ly cần pha
Còn 1 ly cần pha
Hết đơn!
```

#### ☕ PYTHON · Ví dụ 13
```python
# Mô phỏng phục vụ khách cho đến khi tồn kho không đủ 1 phần (cần 30g cà phê/ly):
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

### 🛡️ Câu hỏi chốt chặn qua bài (Kiểm tra trước khi qua mục tiếp theo):
**Câu hỏi:** Trong vòng lặp `while so_ly_con > 0:`, điều gì xảy ra nếu lập trình viên quên viết dòng `so_ly_con -= 1`?

- [ ] **A.** Vòng lặp chạy đúng 1 lần rồi tự thoát
- [ ] **B.** Vòng lặp chạy mãi mãi (vô hạn)
- [ ] **C.** Python tự động giảm `so_ly_con` xuống 0

---

## MỤC 08/10: Hàm (`def`) & Cơ chế `return`
> 📖 **Tham chiếu bài giảng:** PDF tr. 16–17 · **Chủ đề chính:** *Đóng gói công thức xử lý để tái sử dụng*

Trong quán cà phê, thay vì mỗi lần có đơn mới lại đọc lại toàn bộ công thức tính tiền, ta đặt tên cho cả quy trình đó — mỗi khi cần chỉ việc **gọi tên**. Trong Python, **hàm (function)** là một nhóm câu lệnh có tên, được khai báo một lần bằng từ khóa `def` và có thể gọi lại ở nhiều nơi.

### 💡 Cấu trúc một hàm cơ bản (PDF tr. 17):
```python
def ten_ham(tham_so_1, tham_so_2):
    # khối lệnh xử lý (thụt lề)
    return ket_qua
```
- **Từ khóa `def`:** Bắt đầu định nghĩa hàm, kết thúc dòng tiêu đề bằng dấu `:`.
- **Tham số (Parameter):** Các biến đầu vào liệt kê trong dấu ngoặc `( )` khi định nghĩa hàm (`don_gia`, `so_luong`).
- **Đối số (Argument):** Giá trị thực tế truyền vào khi gọi hàm (`tinh_thanh_tien(25000, 3)`).
- **Từ khóa `return`:** Trả kết quả tính toán ra khỏi hàm và kết thúc hàm ngay lập tức.

> ⚠️ **Phân biệt cực kỳ quan trọng: `return` vs. `print()`**
> - `print(x)` chỉ hiển thị chữ lên màn hình cho người dùng xem, hàm không `return` sẽ tự động trả về `None` → không thể lấy kết quả đem đi cộng, trừ, nhân tiếp!
> - `return x` gửi giá trị `x` về cho nơi gọi hàm để lưu vào biến (`tien = tinh_thanh_tien(25000, 3)`) hoặc tính toán tiếp.

### 💻 Mã nguồn thực hành & Ví dụ Python:
#### ☕ PYTHON · Ví dụ 14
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

#### 🎯 THỰC HÀNH 06 · Viết hàm tính tiền sau giảm giá
**Mã nguồn khởi đầu (Điền vào chỗ trống `...`):**
```python
def tinh_tien_sau_giam(don_gia, so_ly, ty_le_giam):
    tong = don_gia * ...
    phai_tra = tong * (1 - ...)
    return ...

ket_qua = tinh_tien_sau_giam(30000, 4, 0.1)
print(f"Phải trả: {ket_qua}đ")
# Kết quả mong đợi: Phải trả: 108000.0đ
```
**Lời giải hoàn chỉnh:**
```python
def tinh_tien_sau_giam(don_gia, so_ly, ty_le_giam):
    tong = don_gia * so_ly
    phai_tra = tong * (1 - ty_le_giam)
    return phai_tra

ket_qua = tinh_tien_sau_giam(30000, 4, 0.1)
print(f"Phải trả: {ket_qua}đ")
```
**Kết quả chạy trên Console:**
```text
Phải trả: 108000.0đ
```

### 🛡️ Câu hỏi chốt chặn qua bài (Kiểm tra trước khi qua mục tiếp theo):
**Câu hỏi:** Nếu viết một hàm chỉ dùng `print(a * b)` mà không có lệnh `return`, khi gán `kq = ten_ham(5, 3)` thì biến `kq` nhận giá trị gì?

- [ ] **A.** `15`
- [ ] **B.** `None`
- [ ] **C.** `"15"`

---

## MỤC 09/10: Tham số tùy chọn & Hàm trả về nhiều giá trị
> 📖 **Tham chiếu bài giảng:** PDF tr. 18–19 · **Chủ đề chính:** *Tham số mặc định và trả về tuple*

Để hàm linh hoạt khi sử dụng trong kinh doanh, Python hỗ trợ **tham số có giá trị mặc định** và khả năng **trả về nhiều giá trị cùng lúc** thông qua `tuple`.

### 💡 1. Tham số bắt buộc & Tham số tùy chọn (PDF tr. 18):
```python
def tinh_hoa_don(tong, giam_gia=0):
    return tong * (1 - giam_gia)
```
- `tong` là **tham số bắt buộc** (khi gọi hàm bắt buộc phải truyền).
- `giam_gia=0` là **tham số tùy chọn** (có giá trị mặc định là `0`). Nếu không truyền đối số thứ hai (`tinh_hoa_don(100000)`), Python tự dùng `giam_gia = 0`. Nếu có truyền (`tinh_hoa_don(100000, 0.1)`), giá trị truyền vào sẽ thay thế mặc định.
- **Quy tắc vàng (PDF tr. 18):** *Mọi tham số tùy chọn phải đứng **sau** tham số bắt buộc.* Viết `def f(giam_gia=0, tong):` sẽ báo lỗi `SyntaxError`.

### 💡 2. Hàm trả về nhiều giá trị qua `tuple` (PDF tr. 19):
Về bản chất, một hàm Python chỉ trả về **một đối tượng duy nhất**. Nhưng khi viết `return so_ly, tong`, Python tự động đóng gói hai giá trị đó thành một **`tuple`** `(so_ly, tong)`. Ở nơi gọi hàm, ta có thể giải nén (unpack) ngay vào hai biến:
```python
so_ly, tong = thong_ke_don(don, bang_gia)
```

### 💻 Mã nguồn thực hành & Ví dụ Python:
#### ☕ PYTHON · Ví dụ 16
```python
def tinh_hoa_don(tong, giam_gia=0):
    return tong * (1 - giam_gia)

print(tinh_hoa_don(100000))       # dùng mặc định giam_gia=0 -> 100000
print(tinh_hoa_don(100000, 0.1))  # truyền giam_gia=0.1 -> 90000.0
```
**Kết quả in ra (Output):**
```text
100000
90000.0
```

#### ☕ PYTHON · Ví dụ 17
```python
bang_gia = {"Cà phê sữa": 25000, "Trà đào": 35000}

def thong_ke_don(don, bang_gia):
    so_ly = len(don)
    tong = sum(bang_gia[ly] for ly in don)
    return so_ly, tong   # trả về tuple (so_ly, tong)

don = ["Cà phê sữa", "Trà đào", "Cà phê sữa"]
so_ly, tong = thong_ke_don(don, bang_gia)
print(f"Đơn có {so_ly} ly, tổng {tong}đ")
```
**Kết quả in ra (Output):**
```text
Đơn có 3 ly, tổng 85000đ
```

#### ☕ PYTHON · Ví dụ 18
```python
# Truyền đối số theo tên (keyword arguments) giúp code dễ đọc:
def tinh_don_giao(tien_hang, phi_ship=15000, giam_gia=0):
    return tien_hang * (1 - giam_gia) + phi_ship

print("Đơn thường:", tinh_don_giao(100000))
print("Freeship & giảm 10%:", tinh_don_giao(100000, phi_ship=0, giam_gia=0.1))
```
**Kết quả in ra (Output):**
```text
Đơn thường: 115000
Freeship & giảm 10%: 90000.0
```

### 🛡️ Câu hỏi chốt chặn qua bài (Kiểm tra trước khi qua mục tiếp theo):
**Câu hỏi:** Khi một hàm kết thúc bằng `return so_ly, tong`, Python thực chất trả về đối tượng kiểu gì?

- [ ] **A.** `list`
- [ ] **B.** `tuple`
- [ ] **C.** `dict`

---

## MỤC 10/10: Bài tập mẫu tổng hợp có lời giải
> 📖 **Tham chiếu bài giảng:** PDF tr. 9–10, 14–15, 20–21, 25 · **Chủ đề chính:** *3 bài luyện tập trong slide & máy tính hóa đơn hoàn chỉnh*

Mục cuối cùng tổng hợp toàn bộ kiến thức Buổi 3 qua **3 bài luyện tập chính thức trong PDF** (Kiểm tra ưu đãi, Tính tiền đơn hàng bằng `for`, Hàm tính hóa đơn hoàn chỉnh) và **1 bài toán mở rộng** xử lý nhiều đơn hàng trong ca bán hàng của NeuTech Coffee.

### 💻 Mã nguồn thực hành & Ví dụ Python:
#### ☕ PYTHON · Ví dụ 19 (Luyện tập 1 · PDF tr. 9–10)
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

#### ☕ PYTHON · Ví dụ 20 (Luyện tập 2 · PDF tr. 14–15)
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

#### ☕ PYTHON · Ví dụ 21 (Luyện tập 3 · PDF tr. 20–21)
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

#### ☕ PYTHON · Ví dụ 22 (Tổng hợp mở rộng — Thống kê ca bán hàng)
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

> 📌 **Bước tiếp theo (PDF tr. 25):** Sau khi làm chủ biến, kiểu dữ liệu, chuỗi, từ điển, điều kiện, vòng lặp và hàm, bạn đã sẵn sàng bước sang Buổi 4 & 5 với các thư viện phân tích dữ liệu chuyên sâu: **NumPy, pandas, matplotlib**.

### 🛡️ Câu hỏi chốt chặn qua bài (Kiểm tra trước khi qua mục tiếp theo):
**Câu hỏi:** Trong Luyện tập 3 (`bang_gia = {"Cà phê sữa": 25000, "Trà đào": 35000}`), nếu `don_hang = ["Cà phê sữa", "Trà đào", "Cà phê sữa"]` và `la_thanh_vien = True`, hàm `tinh_hoa_don` trả về bao nhiêu?

- [ ] **A.** `85000`
- [ ] **B.** `76500.0`
- [ ] **C.** `60000`

---

## ĐÁNH GIÁ CUỐI BÀI: Kiểm tra tổng kết & Chứng nhận hoàn thành
> Để nhận chứng nhận hoàn thành bài học, người học cần trả lời đúng **tối thiểu 7/8 câu hỏi tổng kết**.

### Câu 1. Phương thức nào đổi toàn bộ chuỗi thành chữ thường?
- [ ] **A.** `upper()`
- [ ] **B.** `lower()`
- [ ] **C.** `strip()`

### Câu 2. Phương thức `strip()` dùng để làm gì với chuỗi?
- [ ] **A.** Bỏ khoảng trắng ở hai đầu chuỗi
- [ ] **B.** Tách chuỗi thành list
- [ ] **C.** Đổi chữ thường thành chữ hoa

### Câu 3. Cách viết nào tạo `f-string` chèn biến `ten` đúng?
- [ ] **A.** `"Khách {ten}"`
- [ ] **B.** `f"Khách {ten}"`
- [ ] **C.** `f"Khách ten"`

### Câu 4. Cho `bang_gia = {"Bạc xỉu": 30000}`, cách lấy giá `"Bạc xỉu"` là gì?
- [ ] **A.** `bang_gia[0]`
- [ ] **B.** `bang_gia["Bạc xỉu"]`
- [ ] **C.** `bang_gia(0)`

### Câu 5. Khối lệnh bên trong `if` được xác định bằng gì?
- [ ] **A.** Dấu ngoặc nhọn `{}`
- [ ] **B.** Việc lùi đầu dòng (thụt lề)
- [ ] **C.** Dấu chấm phẩy `;`

### Câu 6. Đối tượng nào KHÔNG thể duyệt trực tiếp bằng vòng lặp `for`?
- [ ] **A.** `list`
- [ ] **B.** `str` (chuỗi)
- [ ] **C.** `int` (số nguyên)

### Câu 7. Cho `def tinh_hoa_don(tong, giam_gia=0):`. Phát biểu nào đúng?
- [ ] **A.** Nếu không truyền `giam_gia`, Python dùng mặc định `0`
- [ ] **B.** Tham số `giam_gia` là bắt buộc
- [ ] **C.** Tham số tùy chọn đứng trước tham số bắt buộc

### Câu 8. Khi hàm viết `return so_ly, tong`, Python trả về kiểu dữ liệu gì?
- [ ] **A.** `list`
- [ ] **B.** `tuple`
- [ ] **C.** `dict`

---

## 🎓 Mẫu chứng nhận hoàn thành bài học (Certificate Text Format)
Khi sinh viên đạt từ 7/8 câu trở lên và hoàn thành đầy đủ 10 mục học, hệ thống sẽ cấp mã chứng nhận offline và cho phép xuất ảnh PNG chứng nhận theo mẫu:
```text
========================================================================================
                      CỔNG HỌC LIỆU TRỰC TUYẾN · DATA SCIENCE
                          CHỨNG NHẬN HOÀN THÀNH BÀI HỌC
                               XÁC NHẬN NGƯỜI HỌC
                               
Họ và tên:     [Tên sinh viên]
Mã học viên:   [Mã sinh viên]   |   Lớp / Khóa: [Mã lớp]
Nội dung:      BÀI 3: GIỚI THIỆU NGÔN NGỮ LẬP TRÌNH PYTHON (PHẦN 2)
Tiến độ:       10/10 mục học hoàn thành
Kiểm tra cuối: [Điểm]/8 câu đạt chuẩn
Hình thức:     Tự học và đánh giá offline trên trình duyệt tương tác
Mã xác nhận:   DS3-[MãSV]-[MãNgẫuNhiên]
========================================================================================
```

---

## 🔑 Bảng đáp án & Giải thích (Answer Key)

### 1. Đáp án câu hỏi chốt chặn từng mục (10 Checkpoints)
| Mục | Tiêu đề chuyên đề | Đáp án | Giải thích ngắn gọn |
| :---: | :--- | :---: | :--- |
| **01** | Từ dữ liệu đơn lẻ đến quy trình tự động | **B** | Từ điển (`dict`) cho phép tra giá theo tên món và `if / elif / else` xử lý các mức ưu đãi. |
| **02** | Các phương thức xử lý chuỗi (`str`) | **B** | Phương thức `strip()` tạo chuỗi mới chứ không sửa chuỗi gốc, nên `s` vẫn là `" an "`. |
| **03** | Định dạng chuỗi với `f-string` | **B** | Phải có tiền tố `f` trước dấu nháy và tên biến đặt trong ngoặc nhọn `{ }`. |
| **04** | Từ điển (`dict`) & Tra cứu khóa–giá trị | **B** | Truy cập phần tử từ điển bằng cặp ngoặc vuông chứa tên khóa `bang_gia["Bạc xỉu"]`. |
| **05** | Câu lệnh điều kiện `if / elif / else` | **B** | Cấu trúc `if/elif/else` kiểm tra từ trên xuống, gặp nhánh đúng đầu tiên sẽ thực thi và bỏ qua các nhánh sau. |
| **06** | Vòng lặp `for` & Duyệt dữ liệu | **B** | Số nguyên (`int`) không phải đối tượng duyệt được (iterable); cần dùng `range(10)`. |
| **07** | Vòng lặp `while` & Điều kiện dừng | **B** | Điều kiện `so_ly_con > 0` luôn đúng dẫn đến vòng lặp vô hạn. |
| **08** | Hàm (`def`) & Cơ chế `return` | **B** | Hàm không có câu lệnh `return` sẽ mặc định trả về `None`. |
| **09** | Tham số tùy chọn & Trả về nhiều giá trị | **B** | `return a, b` đóng gói hai giá trị thành một `tuple` `(a, b)`. |
| **10** | Bài tập mẫu tổng hợp có lời giải | **B** | Tổng gốc `25000 + 35000 + 25000 = 85000`; giảm 10% còn `85000 * 0.9 = 76500.0`. |

### 2. Đáp án bài kiểm tra tổng kết cuối bài (8 câu Quiz)
| Câu | Đáp án đúng | Chi tiết phương án |
| :---: | :---: | :--- |
| **1** | **B** | `lower()` |
| **2** | **A** | Bỏ khoảng trắng ở hai đầu chuỗi |
| **3** | **B** | `f"Khách {ten}"` |
| **4** | **B** | `bang_gia["Bạc xỉu"]` |
| **5** | **B** | Việc lùi đầu dòng (thụt lề) |
| **6** | **C** | `int` (số nguyên) |
| **7** | **A** | Nếu không truyền `giam_gia`, Python dùng mặc định `0` |
| **8** | **B** | `tuple` |
