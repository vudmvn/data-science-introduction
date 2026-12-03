# Phiếu Bài Tập Tự Làm & Vận Dụng — Bài 3: Lập trình Python Cơ bản (Phần 2)
## Học phần: Khoa học Dữ liệu Cơ bản trong Kinh tế & Kinh doanh (FDA.6.1.2.01.V) — NEU

> **Thời gian làm bài gợi ý:** 60 – 90 phút  
> **Quy mô:** 10 bài tập lập trình lớn · **Tổng điểm:** 100 điểm (10 điểm/bài)  
> **Tệp giao diện tự chấm trực tuyến:** [`bai-3-bai-tap-tu-lam.html`](./bai-3-bai-tap-tu-lam.html)  
> **Tài liệu học tập nguồn:** `Bài 3_Giới thiệu ngôn ngữ lập trình Python_B2.pdf` (25 trang)

---

## 📊 Cấu trúc ma trận bài tập thực hành (10 bài - 100 điểm)

| STT | Mã bài | Tên bài tập | Nhóm nghiệp vụ | Thang điểm | Nội dung kỹ thuật trọng tâm |
| :---: | :---: | :--- | :---: | :---: | :--- |
| 1 | `p01` | **Chuẩn hóa tên món & in phiếu f-string** | Bán hàng | **10 điểm** | Phương thức chuỗi `.strip()`, `.title()`, `.lower()`, định dạng `f-string` |
| 2 | `p02` | **Tra cứu và cập nhật bảng giá từ điển** | Bán hàng | **10 điểm** | Từ điển `dict`: tra cứu khóa, sửa giá, thêm khóa mới, `.get()` |
| 3 | `p03` | **Phân loại ưu đãi khách hàng** | Khuyến mãi | **10 điểm** | Cấu trúc điều kiện `if / elif / else` xử lý 3 mức ưu đãi |
| 4 | `p04` | **Tính tổng hóa đơn bằng vòng lặp for** | Bán hàng | **10 điểm** | Duyệt `list` bằng `for`, tra giá từ `dict`, tích lũy `tong_tien` và `so_ly` |
| 5 | `p05` | **Kiểm soát pha chế theo tồn kho với while** | Tồn kho | **10 điểm** | Vòng lặp `while`, giảm trừ tồn kho `bot_ton -= dinh_muc`, tránh lặp vô hạn |
| 6 | `p06` | **Viết hàm tính hóa đơn có tham số mặc định** | Bán hàng | **10 điểm** | Khai báo hàm `def`, tham số tùy chọn `giam_gia=0`, `return` |
| 7 | `p07` | **Hàm tính hóa đơn hoàn chỉnh từ giỏ hàng** | Bán hàng | **10 điểm** | Kết hợp `def` + `for` + `dict` + `if` + `f-string` |
| 8 | `p08` | **Hàm thống kê đơn hàng trả về nhiều giá trị** | Phân tích | **10 điểm** | Hàm trả về `tuple` (`return so_ly, tong`) và giải nén (unpacking) |
| 9 | `p09` | **Tách chuỗi đơn hàng & đếm tần suất theo món** | Marketing | **10 điểm** | Chuỗi `.split(",")`, `.strip().lower()`, thống kê số lượng vào `dict` |
| 10 | `p10` | **Phân tích và tổng hợp ca bán hàng** | Quản trị | **10 điểm** | Viết hàm dùng `for` + `if` trả về tổng doanh thu, số đơn Freeship, đơn lớn nhất |
| | | **TỔNG CỘNG** | | **100 điểm** | **10 bài thực hành lập trình Python nghiệp vụ** |

---

## 📝 Chi tiết 10 bài tập tự làm

## Bài 01. Chuẩn hóa tên món & in phiếu bằng f-string
- **Mã bài tập:** `p01` | **Nhóm chuyên môn:** `Bán hàng` | **Thang điểm:** `10 điểm`  

> **Bối cảnh nghiệp vụ:**  
> Dữ liệu đơn đặt hàng online từ khách thường bị dư khoảng trắng và viết hoa/thường không đồng nhất. Hãy chuẩn hóa tên khách, tên món và in phiếu thanh toán gọn gàng bằng `f-string`.

### Yêu cầu thực hiện:
1. Chuẩn hóa `ten_khach_tho` (bỏ khoảng trắng 2 đầu, viết hoa chữ cái đầu mỗi từ) lưu vào `ten_khach`.
2. Chuẩn hóa `ten_mon_tho` (bỏ khoảng trắng 2 đầu, chuyển toàn bộ thành chữ thường) lưu vào `ten_mon`.
3. Tính `tong_tien = so_ly * don_gia`.
4. Dùng `f-string` in đúng mẫu: `Khách Nguyễn Văn An mua 2 ly trà đào, tổng 70000đ`.

### Đầu ra mẫu cần đạt:
```text
Khách Nguyễn Văn An mua 2 ly trà đào, tổng 70000đ
```

### Tiêu chí chấm điểm (10 điểm):
- **Tên khách đã chuẩn hóa** (`ten_khach`): `2 điểm`
- **Tên món đã chuẩn hóa** (`ten_mon`): `2 điểm`
- **Tổng tiền** (`tong_tien`): `3 điểm`
- **Đầu ra theo mẫu** (`__output__`): `3 điểm`

### Mã nguồn khởi đầu (Điền vào chỗ trống `...`):
```python
# DỮ LIỆU ĐẦU VÀO MẪU (ĐÃ CHO)
ten_khach_tho = "  nguyễn văn an  "
ten_mon_tho = "  TRÀ ĐÀO  "
so_ly = 2
don_gia = 35000
# === KẾT THÚC DỮ LIỆU MẪU ===

# PHẦN SINH VIÊN VIẾT TIẾP (ĐIỀN VÀO CHỖ TRỐNG ...)
# Yêu cầu 1: Bỏ khoảng trắng 2 đầu và viết hoa chữ cái đầu mỗi từ (.strip().title())
ten_khach = ten_khach_tho.strip().title() if False else ...

# Yêu cầu 2: Bỏ khoảng trắng 2 đầu và chuyển chữ thường (.strip().lower())
ten_mon = ten_mon_tho. ...(). ...()

# Yêu cầu 3: Tính tổng tiền
tong_tien = so_ly * ...

# Yêu cầu 4: In đúng mẫu bằng f-string
print(f"Khách {...} mua {...} ly {...}, tổng {...}đ")
```

> 💡 **Gợi ý phương pháp:** Dùng `.strip().title()` cho tên khách và `.strip().lower()` cho tên món; chèn biến bằng `f"...{bien}..."`.

---

## Bài 02. Tra cứu và cập nhật bảng giá từ điển
- **Mã bài tập:** `p02` | **Nhóm chuyên môn:** `Bán hàng` | **Thang điểm:** `10 điểm`  

> **Bối cảnh nghiệp vụ:**  
> NeuTech Coffee lưu bảng giá trong một từ điển `bang_gia`. Quán cần tra giá cũ, cập nhật giá mới, bổ sung món mới và kiểm tra an toàn một món chưa có trong thực đơn.

### Yêu cầu thực hiện:
1. Tra giá hiện tại của `mon_can_tra` trong `bang_gia` và lưu vào `gia_cu`.
2. Cập nhật giá của `mon_can_tra` thành `gia_moi`.
3. Thêm cặp khóa–giá trị `mon_them: gia_mon_them` vào `bang_gia`.
4. Dùng `.get("Matcha", 0)` để lấy giá an toàn của `"Matcha"` lưu vào `gia_matcha`.
5. Dùng `f-string` in đúng mẫu: `Số món: 4 | Giá mới: 32000đ`.

### Đầu ra mẫu cần đạt:
```text
Số món: 4 | Giá mới: 32000đ
```

### Tiêu chí chấm điểm (10 điểm):
- **Giá cũ** (`gia_cu`): `2 điểm`
- **Bảng giá sau cập nhật** (`bang_gia`): `3 điểm`
- **Tra cứu an toàn** (`gia_matcha`): `2 điểm`
- **Đầu ra theo mẫu** (`__output__`): `3 điểm`

### Mã nguồn khởi đầu (Điền vào chỗ trống `...`):
```python
# DỮ LIỆU ĐẦU VÀO MẪU (ĐÃ CHO)
bang_gia = {"Cà phê đen": 20000, "Cà phê sữa": 25000, "Bạc xỉu": 30000}
mon_can_tra = "Bạc xỉu"
gia_moi = 32000
mon_them = "Cà phê muối"
gia_mon_them = 28000
# === KẾT THÚC DỮ LIỆU MẪU ===

# PHẦN SINH VIÊN VIẾT TIẾP (ĐIỀN VÀO CHỖ TRỐNG ...)
gia_cu = bang_gia[...]
bang_gia[...] = gia_moi
bang_gia[...] = gia_mon_them
gia_matcha = bang_gia.get("Matcha", ...)
print(f"Số món: {len(...)} | Giá mới: {bang_gia[mon_can_tra]}đ")
```

> 💡 **Gợi ý phương pháp:** Truy cập hoặc gán khóa dict bằng `bang_gia[ten_khoa]`; `.get(khoa, 0)` tránh lỗi `KeyError`.

---

## Bài 03. Phân loại ưu đãi khách hàng
- **Mã bài tập:** `p03` | **Nhóm chuyên môn:** `Khuyến mãi` | **Thang điểm:** `10 điểm`  

> **Bối cảnh nghiệp vụ:**  
> Áp dụng chính sách khuyến mãi của NeuTech Coffee: thành viên được giảm 10%; nếu không phải thành viên nhưng hóa đơn từ 100.000đ trở lên được tặng nước; các trường hợp còn lại tính giá thường.

### Yêu cầu thực hiện:
1. Dùng `if / elif / else` gán biến `uu_dai` là `"Giảm 10%"`, `"Tặng nước"`, hoặc `"Giá thường"`.
2. Tính biến `thanh_toan`: giảm 10% (`tong_goc * 0.9`) nếu là thành viên, ngược lại giữ nguyên `tong_goc`.
3. In đúng mẫu: `Ưu đãi: Tặng nước | Thanh toán: 120000` (dùng `int(thanh_toan)` khi in).

### Đầu ra mẫu cần đạt:
```text
Ưu đãi: Tặng nước | Thanh toán: 120000
```

### Tiêu chí chấm điểm (10 điểm):
- **Nhãn ưu đãi** (`uu_dai`): `3 điểm`
- **Số tiền thanh toán** (`thanh_toan`): `4 điểm`
- **Đầu ra theo mẫu** (`__output__`): `3 điểm`

### Mã nguồn khởi đầu (Điền vào chỗ trống `...`):
```python
# DỮ LIỆU ĐẦU VÀO MẪU (ĐÃ CHO)
la_thanh_vien = False
tong_goc = 120000
# === KẾT THÚC DỮ LIỆU MẪU ===

# PHẦN SINH VIÊN VIẾT TIẾP (ĐIỀN VÀO CHỖ TRỐNG ...)
if ...:
    uu_dai = "Giảm 10%"
    thanh_toan = tong_goc * 0.9
elif tong_goc >= ...:
    uu_dai = "Tặng nước"
    thanh_toan = tong_goc
else:
    uu_dai = ...
    thanh_toan = tong_goc

print(f"Ưu đãi: {uu_dai} | Thanh toán: {int(thanh_toan)}")
```

> 💡 **Gợi ý phương pháp:** Kiểm tra `la_thanh_vien` ở nhánh `if` đầu tiên; khi kiểm tra điều kiện hóa đơn ở `elif`, dùng `>= 100000`.

---

## Bài 04. Tính tổng hóa đơn bằng vòng lặp for
- **Mã bài tập:** `p04` | **Nhóm chuyên môn:** `Bán hàng` | **Thang điểm:** `10 điểm`  

> **Bối cảnh nghiệp vụ:**  
> Khách hàng đặt một danh sách các món trong `don_hang`. Hãy dùng vòng lặp `for` kết hợp bảng giá `bang_gia` để tính tổng tiền và tổng số ly.

### Yêu cầu thực hiện:
1. Khởi tạo `tong_tien = 0` và `so_ly = 0`.
2. Dùng `for` duyệt từng `mon` trong `don_hang`, cộng dồn `bang_gia[mon]` vào `tong_tien` và cộng `1` vào `so_ly`.
3. In đúng mẫu: `Đơn 3 ly - Tổng: 85000đ`.

### Đầu ra mẫu cần đạt:
```text
Đơn 3 ly - Tổng: 85000đ
```

### Tiêu chí chấm điểm (10 điểm):
- **Tổng tiền** (`tong_tien`): `4 điểm`
- **Số ly** (`so_ly`): `3 điểm`
- **Đầu ra theo mẫu** (`__output__`): `3 điểm`

### Mã nguồn khởi đầu (Điền vào chỗ trống `...`):
```python
# DỮ LIỆU ĐẦU VÀO MẪU (ĐÃ CHO)
bang_gia = {"Cà phê sữa": 25000, "Trà đào": 35000, "Cà phê đen": 20000}
don_hang = ["Cà phê sữa", "Trà đào", "Cà phê sữa"]
# === KẾT THÚC DỮ LIỆU MẪU ===

# PHẦN SINH VIÊN VIẾT TIẾP (ĐIỀN VÀO CHỖ TRỐNG ...)
tong_tien = ...
so_ly = ...
for mon in ...:
    tong_tien += bang_gia[...]
    so_ly += 1

print(f"Đơn {so_ly} ly - Tổng: {tong_tien}đ")
```

> 💡 **Gợi ý phương pháp:** Khởi tạo cả `tong_tien` và `so_ly` bằng `0` trước vòng lặp `for`.

---

## Bài 05. Kiểm soát pha chế theo tồn kho với while
- **Mã bài tập:** `p05` | **Nhóm chuyên môn:** `Tồn kho` | **Thang điểm:** `10 điểm`  

> **Bối cảnh nghiệp vụ:**  
> Quầy pha chế còn `bot_ton` gram bột cà phê, mỗi ly tiêu tốn `dinh_muc` gram. Dùng vòng lặp `while` mô phỏng quá trình pha từng ly cho tới khi không đủ định mức cho 1 ly nữa.

### Yêu cầu thực hiện:
1. Khởi tạo `so_ly_pha = 0`.
2. Dùng `while` lặp khi `bot_ton >= dinh_muc`: mỗi vòng trừ `dinh_muc` khỏi `bot_ton` và tăng `so_ly_pha` lên 1.
3. Gán `bot_con = bot_ton` sau vòng lặp.
4. In đúng mẫu: `Pha được: 3 ly | Còn dư: 10g`.

### Đầu ra mẫu cần đạt:
```text
Pha được: 3 ly | Còn dư: 10g
```

### Tiêu chí chấm điểm (10 điểm):
- **Số ly pha được** (`so_ly_pha`): `4 điểm`
- **Bột còn dư** (`bot_con`): `3 điểm`
- **Đầu ra theo mẫu** (`__output__`): `3 điểm`

### Mã nguồn khởi đầu (Điền vào chỗ trống `...`):
```python
# DỮ LIỆU ĐẦU VÀO MẪU (ĐÃ CHO)
bot_ton = 100
dinh_muc = 30
# === KẾT THÚC DỮ LIỆU MẪU ===

# PHẦN SINH VIÊN VIẾT TIẾP (ĐIỀN VÀO CHỖ TRỐNG ...)
so_ly_pha = 0
while bot_ton >= ...:
    bot_ton -= ...
    so_ly_pha += ...

bot_con = bot_ton
print(f"Pha được: {so_ly_pha} ly | Còn dư: {bot_con}g")
```

> 💡 **Gợi ý phương pháp:** Dòng `bot_ton -= dinh_muc` đảm bảo điều kiện `while` tiến tới sai để không lặp vô hạn.

---

## Bài 06. Viết hàm tính hóa đơn có tham số mặc định
- **Mã bài tập:** `p06` | **Nhóm chuyên môn:** `Bán hàng` | **Thang điểm:** `10 điểm`  

> **Bối cảnh nghiệp vụ:**  
> Thu ngân cần một hàm `tinh_hoa_don(tong, giam_gia=0)` tái sử dụng được cho cả khách thường (không truyền giảm giá) và khách có mã ưu đãi.

### Yêu cầu thực hiện:
1. Định nghĩa hàm `tinh_hoa_don(tong, giam_gia=0)` trả về `tong * (1 - giam_gia)`.
2. Gọi `gia_mac_dinh = tinh_hoa_don(tong_don)` (chỉ truyền 1 đối số).
3. Gọi `gia_uu_dai = tinh_hoa_don(tong_don, ty_le_giam)`.
4. In đúng mẫu: `Mặc định: 100000 | Ưu đãi: 90000.0`.

### Đầu ra mẫu cần đạt:
```text
Mặc định: 100000 | Ưu đãi: 90000.0
```

### Tiêu chí chấm điểm (10 điểm):
- **Kết quả mặc định** (`gia_mac_dinh`): `3 điểm`
- **Kết quả có ưu đãi** (`gia_uu_dai`): `3 điểm`
- **Kiểm thử hàm với tham số ẩn** (`_fn_ok`): `2 điểm`
- **Đầu ra theo mẫu** (`__output__`): `2 điểm`

### Mã nguồn khởi đầu:
```python
# DỮ LIỆU ĐẦU VÀO MẪU (ĐÃ CHO)
tong_don = 100000
ty_le_giam = 0.1
# === KẾT THÚC DỮ LIỆU MẪU ===

# PHẦN SINH VIÊN VIẾT TIẾP
# Yêu cầu 1: Định nghĩa hàm tinh_hoa_don(tong, giam_gia=0) trả về tong * (1 - giam_gia)


# Yêu cầu 2: Gọi hàm chỉ truyền tong_don, lưu vào gia_mac_dinh


# Yêu cầu 3: Gọi hàm truyền cả tong_don và ty_le_giam, lưu vào gia_uu_dai


# Yêu cầu 4: In đúng mẫu: Mặc định: 100000 | Ưu đãi: 90000.0

```

> 💡 **Gợi ý phương pháp:** Tham số tùy chọn `giam_gia=0` phải đứng sau tham số bắt buộc `tong`.

---

## Bài 07. Hàm tính hóa đơn hoàn chỉnh từ giỏ hàng
- **Mã bài tập:** `p07` | **Nhóm chuyên môn:** `Bán hàng` | **Thang điểm:** `10 điểm`  

> **Bối cảnh nghiệp vụ:**  
> Thực hiện bài toán Luyện tập 3 trong giáo trình: viết hàm tính tổng hóa đơn từ danh sách món `don_hang`, bảng giá `bang_gia`, và giảm 10% nếu là thành viên.

### Yêu cầu thực hiện:
1. Viết hàm `tinh_don_hang(don_hang, bang_gia, la_thanh_vien=False)` dùng `for` cộng tiền các món trong `don_hang`.
2. Nếu `la_thanh_vien` là `True`, nhân tổng tiền với `0.9` và `return` tổng tiền.
3. Gọi hàm với `don_hang`, `bang_gia`, `la_thanh_vien`, lưu kết quả vào `tong_thanh_toan`.
4. Dùng `f-string` in đúng mẫu: `Tổng hóa đơn: 76500.0đ`.

### Đầu ra mẫu cần đạt:
```text
Tổng hóa đơn: 76500.0đ
```

### Tiêu chí chấm điểm (10 điểm):
- **Tổng thanh toán** (`tong_thanh_toan`): `5 điểm`
- **Kiểm thử hàm với dữ liệu ẩn** (`_fn_ok`): `2 điểm`
- **Đầu ra theo mẫu** (`__output__`): `3 điểm`

### Mã nguồn khởi đầu:
```python
# DỮ LIỆU ĐẦU VÀO MẪU (ĐÃ CHO)
bang_gia = {"Cà phê sữa": 25000, "Trà đào": 35000, "Bạc xỉu": 30000}
don_hang = ["Cà phê sữa", "Trà đào", "Cà phê sữa"]
la_thanh_vien = True
# === KẾT THÚC DỮ LIỆU MẪU ===

# PHẦN SINH VIÊN VIẾT TIẾP
# Yêu cầu 1 & 2: Định nghĩa hàm tinh_don_hang(don_hang, bang_gia, la_thanh_vien=False)


# Yêu cầu 3: Gọi hàm và lưu kết quả vào tong_thanh_toan


# Yêu cầu 4: In đúng mẫu bằng f-string: Tổng hóa đơn: 76500.0đ

```

> 💡 **Gợi ý phương pháp:** Trong hàm, khởi tạo `tong = 0`, lặp `for mon in don_hang: tong += bang_gia[mon]`, rồi kiểm tra `if la_thanh_vien:`.

---

## Bài 08. Hàm thống kê đơn hàng trả về nhiều giá trị
- **Mã bài tập:** `p08` | **Nhóm chuyên môn:** `Phân tích` | **Thang điểm:** `10 điểm`  

> **Bối cảnh nghiệp vụ:**  
> Quản lý quán muốn một hàm vừa trả về **số ly** vừa trả về **tổng tiền** của đơn hàng cùng lúc thông qua `tuple`.

### Yêu cầu thực hiện:
1. Định nghĩa hàm `thong_ke_don(don, bang_gia)` tính `so_ly = len(don)` và tổng tiền `tong` của các món trong `don`, rồi `return so_ly, tong`.
2. Gọi hàm và giải nén kết quả vào hai biến `so_ly, tong_tien = thong_ke_don(don_hang, bang_gia)`.
3. In đúng mẫu: `Đơn có 3 ly, tổng 85000đ`.

### Đầu ra mẫu cần đạt:
```text
Đơn có 3 ly, tổng 85000đ
```

### Tiêu chí chấm điểm (10 điểm):
- **Số ly** (`so_ly`): `3 điểm`
- **Tổng tiền** (`tong_tien`): `3 điểm`
- **Kiểm thử hàm trả về tuple** (`_fn_ok`): `2 điểm`
- **Đầu ra theo mẫu** (`__output__`): `2 điểm`

### Mã nguồn khởi đầu:
```python
# DỮ LIỆU ĐẦU VÀO MẪU (ĐÃ CHO)
bang_gia = {"Cà phê sữa": 25000, "Trà đào": 35000, "Cà phê đen": 20000}
don_hang = ["Cà phê sữa", "Trà đào", "Cà phê sữa"]
# === KẾT THÚC DỮ LIỆU MẪU ===

# PHẦN SINH VIÊN VIẾT TIẾP
# Yêu cầu 1: Định nghĩa hàm thong_ke_don(don, bang_gia) trả về tuple (so_ly, tong)


# Yêu cầu 2: Gọi hàm và giải nén vào hai biến so_ly, tong_tien


# Yêu cầu 3: In đúng mẫu: Đơn có 3 ly, tổng 85000đ

```

> 💡 **Gợi ý phương pháp:** Dùng `return so_ly, tong` để trả về tuple 2 phần tử, rồi gán `so_ly, tong_tien = thong_ke_don(...)`.

---

## Bài 09. Tách chuỗi đơn hàng & đếm tần suất theo món
- **Mã bài tập:** `p09` | **Nhóm chuyên môn:** `Marketing` | **Thang điểm:** `10 điểm`  

> **Bối cảnh nghiệp vụ:**  
> Hệ thống gửi về một chuỗi đơn hàng thô ngăn cách bởi dấu phẩy, có khoảng trắng thừa và viết hoa/thường lẫn lộn. Hãy làm sạch danh sách, đếm số lượng từng món và tính tổng doanh thu.

### Yêu cầu thực hiện:
1. Tách `chuoi_don` bằng `.split(",")`, chuẩn hóa từng tên món bằng `.strip().lower()` và lưu vào list `ds_mon_sach`.
2. Dùng vòng lặp `for` đếm số ly của từng món vào từ điển `thong_ke_so_luong`.
3. Tính `tong_doanh_thu` bằng cách tra giá mỗi món trong `bang_gia`.
4. In đúng mẫu: `Số món: 4 | Doanh thu: 105000đ`.

### Đầu ra mẫu cần đạt:
```text
Số món: 4 | Doanh thu: 105000đ
```

### Tiêu chí chấm điểm (10 điểm):
- **Danh sách đã làm sạch** (`ds_mon_sach`): `3 điểm`
- **Thống kê số lượng** (`thong_ke_so_luong`): `3 điểm`
- **Tổng doanh thu** (`tong_doanh_thu`): `2 điểm`
- **Đầu ra theo mẫu** (`__output__`): `2 điểm`

### Mã nguồn khởi đầu:
```python
# DỮ LIỆU ĐẦU VÀO MẪU (ĐÃ CHO)
bang_gia = {"cà phê đen": 20000, "cà phê sữa": 25000, "trà đào": 35000}
chuoi_don = "Cà phê sữa, Trà đào,  cà phê sữa , Cà phê đen"
# === KẾT THÚC DỮ LIỆU MẪU ===

# PHẦN SINH VIÊN VIẾT TIẾP
# Yêu cầu 1: Tách chuoi_don bằng split(",") và làm sạch từng món (.strip().lower()) vào ds_mon_sach


# Yêu cầu 2: Đếm số lượng từng món vào dict thong_ke_so_luong


# Yêu cầu 3: Tính tong_doanh_thu từ ds_mon_sach và bang_gia


# Yêu cầu 4: In đúng mẫu: Số món: 4 | Doanh thu: 105000đ

```

> 💡 **Gợi ý phương pháp:** Khi đếm vào dict, dùng `thong_ke_so_luong[m] = thong_ke_so_luong.get(m, 0) + 1`.

---

## Bài 10. Phân tích và tổng hợp ca bán hàng
- **Mã bài tập:** `p10` | **Nhóm chuyên môn:** `Quản trị` | **Thang điểm:** `10 điểm`  

> **Bối cảnh nghiệp vụ:**  
> Cuối ca sáng, quản lý có danh sách giá trị các hóa đơn `ds_don_hang` và ngưỡng miễn phí giao hàng `nguong_freeship`. Hãy viết hàm tổng hợp chỉ số kinh doanh của cả ca.

### Yêu cầu thực hiện:
1. Định nghĩa hàm `phan_tich_ca(ds_don, nguong)` dùng vòng lặp `for` tính:
   - `tong_dt`: tổng doanh thu các đơn
   - `so_don_freeship`: số lượng đơn có giá trị `>= nguong`
   - `don_lon_nhat`: giá trị đơn cao nhất (hoặc `0` nếu danh sách rỗng)
   - Trả về tuple `(tong_dt, so_don_freeship, don_lon_nhat)`.
2. Gọi hàm và giải nén kết quả vào `tong_dt, so_don_freeship, don_lon_nhat`.
3. In đúng mẫu: `Doanh thu: 400000đ | Freeship: 2 đơn | Cao nhất: 150000đ`.

### Đầu ra mẫu cần đạt:
```text
Doanh thu: 400000đ | Freeship: 2 đơn | Cao nhất: 150000đ
```

### Tiêu chí chấm điểm (10 điểm):
- **Tổng doanh thu** (`tong_dt`): `3 điểm`
- **Số đơn Freeship** (`so_don_freeship`): `3 điểm`
- **Đơn lớn nhất** (`don_lon_nhat`): `2 điểm`
- **Đầu ra theo mẫu** (`__output__`): `2 điểm`

### Mã nguồn khởi đầu:
```python
# DỮ LIỆU ĐẦU VÀO MẪU (ĐÃ CHO)
ds_don_hang = [85000, 120000, 45000, 150000]
nguong_freeship = 100000
# === KẾT THÚC DỮ LIỆU MẪU ===

# PHẦN SINH VIÊN VIẾT TIẾP
# Yêu cầu 1: Định nghĩa hàm phan_tich_ca(ds_don, nguong) trả về (tong_dt, so_don_freeship, don_lon_nhat)


# Yêu cầu 2: Gọi hàm và giải nén vào tong_dt, so_don_freeship, don_lon_nhat


# Yêu cầu 3: In đúng mẫu: Doanh thu: 400000đ | Freeship: 2 đơn | Cao nhất: 150000đ

```

> 💡 **Gợi ý phương pháp:** Trong vòng lặp `for d in ds_don:`, vừa cộng `tong_dt += d`, vừa kiểm tra `if d >= nguong:` và `if d > don_lon_nhat:`.

---
